# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'mainwindow.ui'
#
# Created by: PyQt5 UI code generator 5.14.2
#
# WARNING! All changes made in this file will be lost!


from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(1027, 580)
        self.label = QtWidgets.QLabel(Dialog)
        self.label.setGeometry(QtCore.QRect(20, 125, 68, 21))
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setBold(True)
        font.setWeight(75)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.SP_SP = QtWidgets.QDoubleSpinBox(Dialog)
        self.SP_SP.setGeometry(QtCore.QRect(110, 120, 71, 32))
        self.SP_SP.setObjectName("SP_SP")
        self.SP_KP = QtWidgets.QDoubleSpinBox(Dialog)
        self.SP_KP.setGeometry(QtCore.QRect(110, 160, 71, 32))
        self.SP_KP.setObjectName("SP_KP")
        self.SP_KI = QtWidgets.QDoubleSpinBox(Dialog)
        self.SP_KI.setGeometry(QtCore.QRect(110, 200, 71, 31))
        self.SP_KI.setObjectName("SP_KI")
        self.SP_KD = QtWidgets.QDoubleSpinBox(Dialog)
        self.SP_KD.setGeometry(QtCore.QRect(110, 240, 71, 32))
        self.SP_KD.setObjectName("SP_KD")
        self.label_2 = QtWidgets.QLabel(Dialog)
        self.label_2.setGeometry(QtCore.QRect(25, 163, 68, 22))
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setBold(True)
        font.setWeight(75)
        self.label_2.setFont(font)
        self.label_2.setObjectName("label_2")
        self.label_3 = QtWidgets.QLabel(Dialog)
        self.label_3.setGeometry(QtCore.QRect(33, 203, 68, 22))
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setBold(True)
        font.setWeight(75)
        self.label_3.setFont(font)
        self.label_3.setObjectName("label_3")
        self.label_4 = QtWidgets.QLabel(Dialog)
        self.label_4.setGeometry(QtCore.QRect(26, 241, 61, 22))
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setBold(True)
        font.setWeight(75)
        self.label_4.setFont(font)
        self.label_4.setObjectName("label_4")
        self.graphicsView = PlotWidget(Dialog)
        self.graphicsView.setGeometry(QtCore.QRect(210, 50, 461, 391))
        self.graphicsView.setObjectName("graphicsView")
        self.progressBar = QtWidgets.QProgressBar(Dialog)
        self.progressBar.setGeometry(QtCore.QRect(40, 400, 118, 24))
        self.progressBar.setProperty("value", 24)
        self.progressBar.setObjectName("progressBar")
        self.label_5 = QtWidgets.QLabel(Dialog)
        self.label_5.setGeometry(QtCore.QRect(10, 290, 121, 21))
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setBold(True)
        font.setWeight(75)
        self.label_5.setFont(font)
        self.label_5.setObjectName("label_5")
        self.label_N = QtWidgets.QLabel(Dialog)
        self.label_N.setGeometry(QtCore.QRect(20, 340, 141, 21))
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setBold(True)
        font.setWeight(75)
        self.label_N.setFont(font)
        self.label_N.setObjectName("label_N")
        self.label_6 = QtWidgets.QLabel(Dialog)
        self.label_6.setGeometry(QtCore.QRect(260, 10, 471, 21))
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setBold(True)
        font.setWeight(75)
        self.label_6.setFont(font)
        self.label_6.setObjectName("label_6")
        self.label_ito = QtWidgets.QLabel(Dialog)
        self.label_ito.setGeometry(QtCore.QRect(20, 10, 131, 101))
        self.label_ito.setObjectName("label_ito")
        self.label_motor = QtWidgets.QLabel(Dialog)
        self.label_motor.setGeometry(QtCore.QRect(10, 460, 181, 131))
        self.label_motor.setObjectName("label_motor")
        self.tabla = QtWidgets.QTableView(Dialog)
        self.tabla.setGeometry(QtCore.QRect(210, 490, 521, 71))
        self.tabla.setObjectName("tabla")
        self.label_7 = QtWidgets.QLabel(Dialog)
        self.label_7.setGeometry(QtCore.QRect(290, 460, 361, 21))
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setBold(True)
        font.setWeight(75)
        self.label_7.setFont(font)
        self.label_7.setObjectName("label_7")
        self.PGN = QtWidgets.QProgressBar(Dialog)
        self.PGN.setGeometry(QtCore.QRect(700, 110, 281, 331))
        self.PGN.setAutoFillBackground(False)
        self.PGN.setStyleSheet("QProgressBar {\n"
"border: 4px solid black;\n"
"text-align: top;\n"
"padding: 1px;\n"
"border-bottom-right-radius: 7px;\n"
"border-bottom-left-radius: 7px;\n"
"background: white\n"
"}\n"
"\n"
"\n"
"QProgressBar::chunk {\n"
"background-image: url(images.jpg);\n"
"border-bottom-right-radius: 7px;\n"
"border-bottom-left-radius: 7px;\n"
"border: 0px solid black;\n"
"}")
        self.PGN.setMaximum(100)
        self.PGN.setProperty("value", 0)
        self.PGN.setAlignment(QtCore.Qt.AlignCenter)
        self.PGN.setTextVisible(False)
        self.PGN.setOrientation(QtCore.Qt.Vertical)
        self.PGN.setInvertedAppearance(False)
        self.PGN.setTextDirection(QtWidgets.QProgressBar.TopToBottom)
        self.PGN.setObjectName("PGN")

        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "MIE PID NIVEL"))
        self.label.setText(_translate("Dialog", "S.P ="))
        self.label_2.setText(_translate("Dialog", "KP ="))
        self.label_3.setText(_translate("Dialog", "KI ="))
        self.label_4.setText(_translate("Dialog", "KD ="))
        self.label_5.setText(_translate("Dialog", "NIVEL:"))
        self.label_N.setText(_translate("Dialog", "TextLabel"))
        self.label_6.setText(_translate("Dialog", "SISTEMA DE CONTROL DE NIVEL"))
        self.label_ito.setText(_translate("Dialog", "TextLabel"))
        self.label_motor.setText(_translate("Dialog", "TextLabel"))
        self.label_7.setText(_translate("Dialog", "Parámetros del sistema de Nivel"))
        self.PGN.setFormat(_translate("Dialog", "%p%"))
from pyqtgraph import PlotWidget
