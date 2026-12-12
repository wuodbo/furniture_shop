# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'CardWindow.ui'
##
## Created by: Qt User Interface Compiler version 6.11.2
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
from PySide6.QtWidgets import (QApplication, QDialog, QLabel, QPushButton,
    QSizePolicy, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(600, 300)
        Dialog.setStyleSheet(u"background-color: #F3E9DC;")
        self.label = QLabel(Dialog)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(190, 10, 221, 31))
        self.label.setStyleSheet(u"color: #6B7A4F;\n"
"font-size: 28px;")
        self.label_image = QLabel(Dialog)
        self.label_image.setObjectName(u"label_image")
        self.label_image.setGeometry(QRect(20, 60, 141, 141))
        self.label_image.setStyleSheet(u"color: #6B7A4F;\n"
"font-size: 18px;\n"
"background-color: #A67C52;")
        self.label_price = QLabel(Dialog)
        self.label_price.setObjectName(u"label_price")
        self.label_price.setGeometry(QRect(180, 110, 141, 31))
        self.label_price.setStyleSheet(u"color: #6B7A4F;\n"
"font-size: 18px;")
        self.label_title = QLabel(Dialog)
        self.label_title.setObjectName(u"label_title")
        self.label_title.setGeometry(QRect(180, 60, 141, 31))
        self.label_title.setStyleSheet(u"color: #6B7A4F;\n"
"font-size: 18px;")
        self.label_quantity = QLabel(Dialog)
        self.label_quantity.setObjectName(u"label_quantity")
        self.label_quantity.setGeometry(QRect(180, 160, 141, 31))
        self.label_quantity.setStyleSheet(u"color: #6B7A4F;\n"
"font-size: 18px;")
        self.pushButton_delete = QPushButton(Dialog)
        self.pushButton_delete.setObjectName(u"pushButton_delete")
        self.pushButton_delete.setGeometry(QRect(470, 160, 101, 41))
        self.pushButton_delete.setStyleSheet(u"background-color: #6B7A4F;\n"
"border-radius: 10px;")
        self.label_total = QLabel(Dialog)
        self.label_total.setObjectName(u"label_total")
        self.label_total.setGeometry(QRect(20, 250, 141, 31))
        self.label_total.setStyleSheet(u"color: #6B7A4F;\n"
"font-size: 18px;")

        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"\u041a\u043e\u0440\u0437\u0438\u043d\u0430", None))
        self.label_image.setText(QCoreApplication.translate("Dialog", u"\u0418\u0437\u043e\u0431\u0440\u0430\u0436\u0435\u043d\u0438\u0435", None))
        self.label_price.setText(QCoreApplication.translate("Dialog", u"\u0426\u0435\u043d\u0430", None))
        self.label_title.setText(QCoreApplication.translate("Dialog", u"\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435", None))
        self.label_quantity.setText(QCoreApplication.translate("Dialog", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e", None))
        self.pushButton_delete.setText(QCoreApplication.translate("Dialog", u"\u0423\u0434\u0430\u043b\u0438\u0442\u044c", None))
        self.label_total.setText(QCoreApplication.translate("Dialog", u"\u0421\u0443\u043c\u043c\u0430 \u0437\u0430\u043a\u0430\u0437\u0430", None))
    # retranslateUi

