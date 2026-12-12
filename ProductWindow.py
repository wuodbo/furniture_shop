# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ProductWindow.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QLabel, QSizePolicy,
    QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(600, 320)
        Dialog.setStyleSheet(u"background-color: #F3E9DC;")
        self.label = QLabel(Dialog)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(190, 10, 221, 31))
        self.label.setStyleSheet(u"color: #6B7A4F;\n"
"font-size: 28px;")
        self.label_image = QLabel(Dialog)
        self.label_image.setObjectName(u"label_image")
        self.label_image.setGeometry(QRect(20, 60, 211, 201))
        self.label_image.setStyleSheet(u"color: #6B7A4F;\n"
"font-size: 28px;\n"
"background-color: #A67C52;")
        self.label_title = QLabel(Dialog)
        self.label_title.setObjectName(u"label_title")
        self.label_title.setGeometry(QRect(250, 60, 151, 31))
        self.label_title.setStyleSheet(u"color: #6B7A4F;\n"
"font-size: 18px;")
        self.label_description = QLabel(Dialog)
        self.label_description.setObjectName(u"label_description")
        self.label_description.setGeometry(QRect(250, 100, 331, 71))
        self.label_description.setStyleSheet(u"color: #6B7A4F;\n"
"font-size: 18px;")
        self.label_price = QLabel(Dialog)
        self.label_price.setObjectName(u"label_price")
        self.label_price.setGeometry(QRect(250, 190, 141, 31))
        self.label_price.setStyleSheet(u"color: #6B7A4F;\n"
"font-size: 18px;")
        self.label_brand = QLabel(Dialog)
        self.label_brand.setObjectName(u"label_brand")
        self.label_brand.setGeometry(QRect(250, 240, 141, 31))
        self.label_brand.setStyleSheet(u"color: #6B7A4F;\n"
"font-size: 18px;")
        self.label_category = QLabel(Dialog)
        self.label_category.setObjectName(u"label_category")
        self.label_category.setGeometry(QRect(410, 190, 171, 31))
        self.label_category.setStyleSheet(u"color: #6B7A4F;\n"
"font-size: 18px;")
        self.label_supplier = QLabel(Dialog)
        self.label_supplier.setObjectName(u"label_supplier")
        self.label_supplier.setGeometry(QRect(410, 240, 171, 31))
        self.label_supplier.setStyleSheet(u"color: #6B7A4F;\n"
"font-size: 18px;")

        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"\u041a\u0430\u0440\u0442\u043e\u0447\u043a\u0430 \u0442\u043e\u0432\u0430\u0440\u0430", None))
        self.label_image.setText(QCoreApplication.translate("Dialog", u"\u0418\u0437\u043e\u0431\u0440\u0430\u0436\u0435\u043d\u0438\u0435", None))
        self.label_title.setText(QCoreApplication.translate("Dialog", u"\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435", None))
        self.label_description.setText(QCoreApplication.translate("Dialog", u"\u041e\u043f\u0438\u0441\u0430\u043d\u0438\u0435", None))
        self.label_price.setText(QCoreApplication.translate("Dialog", u"\u0426\u0435\u043d\u0430", None))
        self.label_brand.setText(QCoreApplication.translate("Dialog", u"\u0411\u0440\u0435\u043d\u0434", None))
        self.label_category.setText(QCoreApplication.translate("Dialog", u"\u041a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u044f", None))
        self.label_supplier.setText(QCoreApplication.translate("Dialog", u"\u041f\u0440\u043e\u0438\u0437\u0432\u043e\u0434\u0438\u0442\u0435\u043b\u044c", None))
    # retranslateUi

