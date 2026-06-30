#Importar sistema
import sys
 
# Impoirtar librerias
import PyQt5
from PyQt5.QtWidgets import *
from PyQt5 import QtCore
from PyQt5.QtGui import QIcon, QPixmap, QMovie, QColor
import numpy as np
import pyqtgraph
from collections import deque
import math
import pandas as pd
from PandasModel import PandasModel


#Numero de elementos a mostar en PLOT (eje x)
Y=deque([0], maxlen=100)
Y2=deque([0], maxlen=100)
Y3=deque([0], maxlen=100)

pyqtgraph.setConfigOption('background','w')
pyqtgraph.setConfigOption('foreground','k')


# Variables del tanque
c = 40 # Circunferencia del tanque
r = 0.5 # Apertura de la valvula
n = 0. # Nivel inicial del tanque
ts = 0.1 # Tiempo de muestreo.
nr = 0

# Variables de PID
e = 0. # Error.
ie = 0. # Integral del error.
de = 0. # Derivada del error.
prev_e = 0. # Variable auxiliar: error anterior.
d_filt = 0.0 #Estado de filtro
 
# Comportamiento deseado.
Ts = 30
Pos = 0.05
 
# Parametros de sistema de segundo orden.
z = abs(math.log(Pos)) / math.sqrt((math.log(Pos))**2 + math.pi**2)
wn = 4 / (z * Ts)
 
# Calcular ganancias en funcion de
# respuesta deseada.
kp = ((2*z*wn*r*c)-1)/r
ki = (c*(wn**2))
kd = 0.
print('Kp=  {}'.format(round(kp,2)))
print('Ki=  {}'.format(round(ki,2)))


# Mandar a llamar la interfaz
import mainwindow_auto
import circular_progress

# Generar la conexion con la interfaz
class MainWindow(QMainWindow, mainwindow_auto.Ui_Dialog):
    # Definir las variables de la interfaz
    def __init__(self):
        super(self.__class__, self).__init__()
        self.setupUi(self)
        self.graphicsView.setYRange(0,6)
        self.graphicsView.setXRange(0,100)
        self.graphicsView.showGrid(x = True, y = True, alpha = 0.5)
        self.graphicsView.setLabel('left', 'Nivel (*1000 l)')
        self.graphicsView.setLabel('bottom', 'Tiempo (s)')
        logoito = QPixmap('ito.png')
        self.movie = QMovie('pump.gif')
        self.label_ito.setPixmap(logoito)
        self.label_motor.setMovie(self.movie)
        self.tabla.setSortingEnabled(True)
        self.updateplot()
        
        #self.graphicsView.setBorder(color='k', width=2)
        self.SP_SP.setKeyboardTracking(False)
        self.SP_SP.valueChanged.connect(self.updateplot)
        self.SP_KP.setKeyboardTracking(False)
        self.SP_KP.valueChanged.connect(self.updateplot)
        self.SP_KI.setKeyboardTracking(False)
        self.SP_KI.valueChanged.connect(self.updateplot)
        self.SP_KD.setKeyboardTracking(False)
        self.SP_KD.valueChanged.connect(self.updateplot)
        
                


    def updateplot(self):
        global Y, Y2, Y3, n, prev_e, ie, nr, KP, KI, KD, N, d_filt
        
        #Obtener Setpoint
        nr = self.SP_SP.value()
        KP = self.SP_KP.value()
        KI = self.SP_KI.value()
        KD = self.SP_KD.value()
        N   = max(self.SP_N.value(), 0.01)   # ← evita N=0 (división/filtro degenerado)
        """
        # Calcular error
        e = nr - n

        # Calcular derivada
        de = (e - prev_e) / ts
        prev_e = e

        # Calcular integral
        ie += e * ts

        # Calcular PID
        U = KP * e + KD * de + KI * ie
        if U <=0:
            Uin=0
        elif U<=5:
            Uin=U
        elif U>5:
            Uin=5"""
        U_min, U_max = 0.0, 5.0

        # ── Error ────────────────────────────────────────────────────
        e = nr - n

        # ── Derivativo con filtro N ───────────────────────────────────
        alpha  = N * ts
        d_filt = (1.0 - alpha) * d_filt + KD * alpha * (e - prev_e) / ts
        prev_e = e                           # ← actualizar DESPUÉS de usar prev_e

        # ── Anti-windup: evaluar con ie actual antes de integrar ─────
        U_raw = KP * e + d_filt + KI * ie

        saturado    = (U_raw >= U_max) or (U_raw <= U_min)
        mismo_signo = (KI * e * U_raw) > 0

        if not (saturado and mismo_signo):
            ie += e * ts

        # ── Salida final ─────────────────────────────────────────────
        U   = KP * e + d_filt + KI * ie
        Uin = max(U_min, min(U_max, U))

        # ── Dinámica del tanque ───────────────────────────────────────
        dn = (-n / (r * c)) + (Uin / c)
        n += dn * ts


        # Calcular dinamica del tanque
        dn = (-n/(r*c))+(Uin/c)
        # Integrar para obtener nivel
        n += dn * ts
        
       
        Y.append(n)
        Y2.append(nr)
        Y3.append(Uin)
        self.graphicsView.plot(Y, pen='b',clear=True)
        self.graphicsView.plot(Y2, pen='g', width=3)
        self.graphicsView.plot(Y3, pen='r', width=3)
        self.label_N.setText('N= {} l'.format(round(n*1000,1)))
        PB=n*40
        
        # --- Circular Progress: NIVEL (azul cian) ---
        nivel_maximo = 6.0
        porcentaje_nivel = int((n / nivel_maximo) * 100)
        self.widget_progress_nivel.setColor(QColor(0, 255, 255))
        self.widget_progress_nivel.setTitle("NIVEL")
        self.widget_progress_nivel.setValue(porcentaje_nivel)

        # --- Circular Progress: ACTUADOR (naranja) ---
        actuador_maximo = 5.0
        porcentaje_actuador = int((Uin / actuador_maximo) * 100)
        self.widget_progress_actuador.setColor(QColor(255, 140, 0))
        self.widget_progress_actuador.setTitle("ACTUADOR")
        self.widget_progress_actuador.setValue(porcentaje_actuador)

        # --- Circular Progress: SET POINT (verde) ---
        porcentaje_sp = int((nr / nivel_maximo) * 100)
        self.widget_progress_sp.setColor(QColor(50, 205, 50))
        self.widget_progress_sp.setTitle("SET POINT")
        self.widget_progress_sp.setValue(porcentaje_sp)
        
        self.progressBar.setValue(int(PB))
        self.PGN.setValue(int(PB))
        
        
        #Tabla
        raw_data={'Sistema':['Tanque'], 'Set Point':['{} l'.format(nr*1000)], 'Nivel':['{} l'.format(round(n*1000,1))], 'Actuador':['{} l/m'.format(round(Uin*1000,1))]}
        df = pd.DataFrame(raw_data, columns = ['Sistema', 'Set Point', 'Nivel', 'Actuador'])
        model = PandasModel(df)
        self.tabla.setModel(model)

        #Animacion
        self.movie.start()
        self.movie.setSpeed(int(Uin*100))
    
# Definir los componentes del sistema
def main():
 # a new app instance
 app = QApplication(sys.argv)
 form = MainWindow()
 form.show()
 form.updateplot()

 timer = QtCore.QTimer()
 timer.timeout.connect(form.updateplot)
 timer.start(100)
 
 sys.exit(app.exec_())
 
#Iniciar el sistema
if __name__ == "__main__":
 main()
