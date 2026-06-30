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
        self.title = ""  # Etiqueta debajo del porcentaje
        
        # Colores personalizables
        self.progress_color = QColor(0, 255, 255)  # Cian por defecto
        self.background_color = QColor(200, 200, 200)  # Gris claro
        self.text_color = QColor(0, 0, 0)  # Negro
        
        # Grosor del círculo
        self.progress_width = 15
        
        # Configurar tamaño mínimo
        self.setMinimumSize(self.width, self.height)
    
    def setValue(self, value):
        """Establece el valor del progreso (0-100)"""
        self.value = int(max(0, min(100, value)))
        self.update()

    def setColor(self, color):
        """Cambia el color del arco de progreso"""
        self.progress_color = color
        self.update()

    def setTitle(self, title):
        """Establece el texto de etiqueta debajo del porcentaje"""
        self.title = title
        self.update()
    
    def paintEvent(self, event):
        """Dibuja el círculo de progreso"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        width = self.width
        height = self.height
        
        # Reservar espacio para el título abajo
        title_height = 24 if self.title else 0
        circle_height = height - title_height
        
        # Rectángulo para el círculo
        rect = QRectF(
            self.progress_width / 2,
            self.progress_width / 2,
            width - self.progress_width,
            circle_height - self.progress_width
        )
        
        # Círculo de fondo
        pen = QPen(self.background_color)
        pen.setWidth(self.progress_width)
        painter.setPen(pen)
        painter.drawArc(rect, 0, 360 * 16)
        
        # Círculo de progreso
        pen.setColor(self.progress_color)
        painter.setPen(pen)
        start_angle = -90 * 16
        span_angle = -int((self.value / 100) * 360 * 16)
        painter.drawArc(rect, start_angle, span_angle)
        
        # Texto del porcentaje
        painter.setPen(self.text_color)
        font = QFont()
        font.setPointSize(24)
        font.setBold(True)
        painter.setFont(font)
        painter.drawText(rect, Qt.AlignCenter, f"{self.value}%")

        # Título debajo del círculo
        if self.title:
            title_rect = QRectF(0, circle_height, width, title_height)
            font_title = QFont()
            font_title.setPointSize(10)
            font_title.setBold(True)
            painter.setFont(font_title)
            painter.setPen(self.progress_color)
            painter.drawText(title_rect, Qt.AlignCenter, self.title)
