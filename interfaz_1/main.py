# Función de inicio de Sistema
import sys

# Librerias PYQT
import PyQt5
from PyQt5.QtWidgets import *
from PyQt5.QtGui import QPixmap #librerias imagenes
from PyQt5 import QtCore
import pyqtgraph
from collections import deque
from PyQt5.QtCore import Qt, QTime, QTimer
import serial

# Importar ventana de interfaz
import mainwindow_auto

# Importar el círculo de progreso
from circular_progress import CircularProgress

#cambio de fondo blanco
#pyqtgraph.setConfigOption('background','w')

# Creación de la ventana principal
class MainWindow(QMainWindow, mainwindow_auto.Ui_Dialog):
    
    def __init__(self):
        super(self.__class__, self).__init__()
        self.setupUi(self) 
        
        #carga de imagenes
        logoito = QPixmap('ito.png')
        logoie = QPixmap('MIE.png')
        
        self.LITO.setPixmap(logoito)
        self.LIE.setPixmap(logoie)
        
        # El widget_progress ya existe gracias a Qt Designer
        # Solo configuramos el timer para animarlo
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_progress)
        self.progress_value = 0
        self.timer.start(50)  # Actualizar cada 50ms

    def update_progress(self):
        value = 90
        self.widget_progress.setValue(value)

def main():
    #Generación de la aplicación
    app = QApplication(sys.argv)
    form = MainWindow()
    form.show()
    # Comando de ejecución continua del programa.
    sys.exit(app.exec_())

# Condición de inicio del programa
if __name__ == "__main__":
    main()