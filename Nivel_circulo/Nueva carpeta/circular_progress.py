# circular_progress.py
from PyQt5.QtWidgets import QWidget
from PyQt5.QtGui import QPainter, QFont, QColor, QPen
from PyQt5.QtCore import Qt, QRectF

class CircularProgress(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        
        # Configuración inicial
        self.value = 0
        self.width = 200
        self.height = 200
        
        # Colores personalizables
        self.progress_color = QColor(0, 255, 255)  # Azul
        self.background_color = QColor(200, 200, 200)  # Gris claro
        self.text_color = QColor(0, 0, 0)  # Negro
        
        # Grosor del círculo
        self.progress_width = 15
        
        # Configurar tamaño mínimo
        self.setMinimumSize(self.width, self.height)
    
    def setValue(self, value):
        """Establece el valor del progreso (0-100)"""
        self.value = int(max(0, min(100, value)))  # Limitar entre 0 y 100, convertir a entero
        self.update()  # Redibujar el widget
    
    def paintEvent(self, event):
        """Dibuja el círculo de progreso"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)  # Suavizado
        
        # Obtener dimensiones
        width = self.width
        height = self.height
        
        # Calcular rectángulo para el círculo
        rect = QRectF(
            self.progress_width / 2,
            self.progress_width / 2,
            width - self.progress_width,
            height - self.progress_width
        )
        
        # Dibujar círculo de fondo
        pen = QPen(self.background_color)
        pen.setWidth(self.progress_width)
        painter.setPen(pen)
        painter.drawArc(rect, 0, 360 * 16)  # 360 grados * 16 (formato Qt)
        
        # Dibujar círculo de progreso
        pen.setColor(self.progress_color)
        painter.setPen(pen)
        # Ángulo de inicio: -90° (arriba), ángulo de barrido: según el valor
        start_angle = -90 * 16
        span_angle = -int((self.value / 100) * 360 * 16)
        painter.drawArc(rect, start_angle, span_angle)
        
        # Dibujar texto con el porcentaje
        painter.setPen(self.text_color)
        font = QFont()
        font.setPointSize(24)
        font.setBold(True)
        painter.setFont(font)
        painter.drawText(rect, Qt.AlignCenter, f"{self.value}%")