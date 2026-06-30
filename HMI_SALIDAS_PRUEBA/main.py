# Librería para funcionalidades de Interprete ventana
import sys
import serial
import serial.tools.list_ports

# Librerías ambiente QT
import PyQt5
from PyQt5.QtWidgets import *
from PyQt5.QtGui import QPixmap
from PyQt5 import QtCore
from collections import deque

# Importar la Interfaz gráfica de QT
import mainwindow_auto

# ── Configuración UART ────────────────────────────────────────────────────────
PORT      = "COM5"       # Windows: "COM3" | Linux: "/dev/ttyUSB0"
BAUD_RATE = 115200

# Generar la ventana principal
class MainWindow(QMainWindow, mainwindow_auto.Ui_Salidas):

    def __init__(self):
        super(self.__class__, self).__init__()
        self.setupUi(self)

        # ── Inicializar puerto serial ─────────────────────────────────────────
        self.ser = None
        self._abrir_serial()

        # ── Conectar señales ──────────────────────────────────────────────────
        self.sal_1.valueChanged.connect(self.SLIDER)

    # ── Conexión serial ───────────────────────────────────────────────────────
    def _abrir_serial(self):
        try:
            self.ser = serial.Serial(
                port     = PORT,
                baudrate = BAUD_RATE,
                bytesize = serial.EIGHTBITS,
                parity   = serial.PARITY_NONE,
                stopbits = serial.STOPBITS_ONE,
                timeout  = 1
            )
            print(f"Puerto abierto: {self.ser.name} a {BAUD_RATE} baudios")
        except serial.SerialException as e:
            print(f"[ERROR] No se pudo abrir {PORT}: {e}")
            self.ser = None

    def _enviar_duty(self, valor: int):
        """Envía el duty cycle como string de 3 dígitos + newline."""
        if self.ser is None or not self.ser.is_open:
            print("[WARN] Puerto serial no disponible.")
            return
        valor = max(0, min(100, int(valor)))
        comando = f"{valor:03d}\n"
        self.ser.write(comando.encode("ascii"))
        print(f"  → Enviado: '{comando.strip()}' ({valor}% duty cycle)")

    # ── Callback del slider ───────────────────────────────────────────────────
    def SLIDER(self):
        S  = self.sal_1.value()
        self.PB1.setValue(S)          # actualiza la progress bar


        # Solo sal_1 controla el PWM por UART
        self._enviar_duty(S)

    # ── Cierre limpio al cerrar la ventana ────────────────────────────────────
    def closeEvent(self, event):
        self._enviar_duty(0)          # apagar PWM antes de salir
        if self.ser and self.ser.is_open:
            self.ser.close()
            print("Puerto cerrado.")
        event.accept()


def main():
    app = QApplication(sys.argv)
    form = MainWindow()
    form.show()

    timer = QtCore.QTimer()
    timer.start(100)

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()