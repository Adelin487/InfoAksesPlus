# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QLabel, QMainWindow,
    QMenuBar, QPushButton, QSizePolicy, QStatusBar,
    QTextEdit, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        font = QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.label.setFont(font)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.label)

        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")

        self.verticalLayout.addWidget(self.label_2)

        self.inputTextEdit = QTextEdit(self.centralwidget)
        self.inputTextEdit.setObjectName(u"inputTextEdit")

        self.verticalLayout.addWidget(self.inputTextEdit)

        self.btnMic = QPushButton(self.centralwidget)
        self.btnMic.setObjectName(u"btnMic")

        self.verticalLayout.addWidget(self.btnMic)

        self.btnSpeak = QPushButton(self.centralwidget)
        self.btnSpeak.setObjectName(u"btnSpeak")

        self.verticalLayout.addWidget(self.btnSpeak)

        self.btnSimplify = QPushButton(self.centralwidget)
        self.btnSimplify.setObjectName(u"btnSimplify")

        self.verticalLayout.addWidget(self.btnSimplify)

        self.btnClear = QPushButton(self.centralwidget)
        self.btnClear.setObjectName(u"btnClear")

        self.verticalLayout.addWidget(self.btnClear)

        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setObjectName(u"label_3")

        self.verticalLayout.addWidget(self.label_3)

        self.outputTextEdit = QTextEdit(self.centralwidget)
        self.outputTextEdit.setObjectName(u"outputTextEdit")

        self.verticalLayout.addWidget(self.outputTextEdit)

        self.chkHighContrast = QCheckBox(self.centralwidget)
        self.chkHighContrast.setObjectName(u"chkHighContrast")

        self.verticalLayout.addWidget(self.chkHighContrast)

        self.chkLargeFont = QCheckBox(self.centralwidget)
        self.chkLargeFont.setObjectName(u"chkLargeFont")

        self.verticalLayout.addWidget(self.chkLargeFont)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 33))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"InfoAkses+ \u2014 Penyederhanaan Informasi Publik \u2014", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Teks Asli (Formal)", None))
        self.btnMic.setText(QCoreApplication.translate("MainWindow", u"\U0001f399\U0000fe0f Input Suara", None))
        self.btnSpeak.setText(QCoreApplication.translate("MainWindow", u"\U0001f50a Bacakan", None))
        self.btnSimplify.setText(QCoreApplication.translate("MainWindow", u"Sederhanakan", None))
        self.btnClear.setText(QCoreApplication.translate("MainWindow", u"Bersihkan", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Hasil Penyederhanaan", None))
        self.chkHighContrast.setText(QCoreApplication.translate("MainWindow", u"Kontras Tinggi", None))
        self.chkLargeFont.setText(QCoreApplication.translate("MainWindow", u"Font Besar", None))
    # retranslateUi

