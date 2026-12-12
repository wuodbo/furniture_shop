# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'AddEditWindow.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QSpinBox,
    QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(400, 670)
        Dialog.setStyleSheet(u"background-color: #F3E9DC;")
        self.pushButton_login = QPushButton(Dialog)
        self.pushButton_login.setObjectName(u"pushButton_login")
        self.pushButton_login.setGeometry(QRect(120, 600, 151, 41))
        self.pushButton_login.setStyleSheet(u"background-color: #6B7A4F;\n"
"border-radius: 10px;")
        self.lineEdit_title = QLineEdit(Dialog)
        self.lineEdit_title.setObjectName(u"lineEdit_title")
        self.lineEdit_title.setGeometry(QRect(70, 60, 251, 41))
        self.lineEdit_title.setStyleSheet(u"background-color: 	#FAF5EE;\n"
"border-radius: 10px;\n"
"color: #6B7A4F;")
        self.label = QLabel(Dialog)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(90, 10, 211, 31))
        self.label.setStyleSheet(u"color: #6B7A4F;\n"
"font-size: 28px;")
        self.spinBox_quantity = QSpinBox(Dialog)
        self.spinBox_quantity.setObjectName(u"spinBox_quantity")
        self.spinBox_quantity.setGeometry(QRect(70, 340, 251, 41))
        self.spinBox_quantity.setStyleSheet(u"background-color: 	#FAF5EE;\n"
"border-radius: 10px;\n"
"color: #6B7A4F;")
        self.comboBox_category = QComboBox(Dialog)
        self.comboBox_category.setObjectName(u"comboBox_category")
        self.comboBox_category.setGeometry(QRect(70, 410, 251, 41))
        self.comboBox_category.setStyleSheet(u"background-color: 	#FAF5EE;\n"
"border-radius: 10px;\n"
"color: #6B7A4F;")
        self.lineEdit_description = QLineEdit(Dialog)
        self.lineEdit_description.setObjectName(u"lineEdit_description")
        self.lineEdit_description.setGeometry(QRect(70, 110, 251, 41))
        self.lineEdit_description.setStyleSheet(u"background-color: 	#FAF5EE;\n"
"border-radius: 10px;\n"
"color: #6B7A4F;")
        self.lineEdit_price = QLineEdit(Dialog)
        self.lineEdit_price.setObjectName(u"lineEdit_price")
        self.lineEdit_price.setGeometry(QRect(70, 160, 251, 41))
        self.lineEdit_price.setStyleSheet(u"background-color: 	#FAF5EE;\n"
"border-radius: 10px;\n"
"color: #6B7A4F;")
        self.lineEdit_brand = QLineEdit(Dialog)
        self.lineEdit_brand.setObjectName(u"lineEdit_brand")
        self.lineEdit_brand.setGeometry(QRect(70, 210, 251, 41))
        self.lineEdit_brand.setStyleSheet(u"background-color: 	#FAF5EE;\n"
"border-radius: 10px;\n"
"color: #6B7A4F;")
        self.lineEdit_unit = QLineEdit(Dialog)
        self.lineEdit_unit.setObjectName(u"lineEdit_unit")
        self.lineEdit_unit.setGeometry(QRect(70, 260, 251, 41))
        self.lineEdit_unit.setStyleSheet(u"background-color: 	#FAF5EE;\n"
"border-radius: 10px;\n"
"color: #6B7A4F;")
        self.label_2 = QLabel(Dialog)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(70, 310, 101, 31))
        self.label_2.setStyleSheet(u"color: #6B7A4F;\n"
"font-size: 18px;")
        self.label_3 = QLabel(Dialog)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(70, 380, 101, 31))
        self.label_3.setStyleSheet(u"color: #6B7A4F;\n"
"font-size: 18px;")
        self.label_4 = QLabel(Dialog)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(70, 450, 151, 31))
        self.label_4.setStyleSheet(u"color: #6B7A4F;\n"
"font-size: 18px;")
        self.comboBox_category_2 = QComboBox(Dialog)
        self.comboBox_category_2.setObjectName(u"comboBox_category_2")
        self.comboBox_category_2.setGeometry(QRect(70, 480, 251, 41))
        self.comboBox_category_2.setStyleSheet(u"background-color: 	#FAF5EE;\n"
"border-radius: 10px;\n"
"color: #6B7A4F;")
        self.lineEdit_image = QLineEdit(Dialog)
        self.lineEdit_image.setObjectName(u"lineEdit_image")
        self.lineEdit_image.setGeometry(QRect(70, 540, 151, 31))
        self.lineEdit_image.setStyleSheet(u"background-color: 	#FAF5EE;\n"
"border-radius: 10px;\n"
"color: #6B7A4F;")
        self.pushButton_image = QPushButton(Dialog)
        self.pushButton_image.setObjectName(u"pushButton_image")
        self.pushButton_image.setGeometry(QRect(240, 540, 81, 31))
        self.pushButton_image.setStyleSheet(u"background-color: #6B7A4F;\n"
"border-radius: 10px;")

        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.pushButton_login.setText(QCoreApplication.translate("Dialog", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c", None))
        self.lineEdit_title.setPlaceholderText(QCoreApplication.translate("Dialog", u"\u0412\u0432\u0435\u0434\u0438\u0442\u0435 \u043d\u0430\u0437\u0432\u0430\u043d\u0438\u0435:", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u0442\u043e\u0432\u0430\u0440", None))
        self.lineEdit_description.setPlaceholderText(QCoreApplication.translate("Dialog", u"\u0412\u0432\u0435\u0434\u0438\u0442\u0435 \u043e\u043f\u0438\u0441\u0430\u043d\u0438\u0435:", None))
        self.lineEdit_price.setPlaceholderText(QCoreApplication.translate("Dialog", u"\u0412\u0432\u0435\u0434\u0438\u0442\u0435 \u0446\u0435\u043d\u0443:", None))
        self.lineEdit_brand.setPlaceholderText(QCoreApplication.translate("Dialog", u"\u0412\u0432\u0435\u0434\u0438\u0442\u0435 \u0431\u0440\u0435\u043d\u0434:", None))
        self.lineEdit_unit.setPlaceholderText(QCoreApplication.translate("Dialog", u"\u0412\u0432\u0435\u0434\u0438\u0442\u0435 \u0435\u0434\u0438\u043d\u0438\u0446\u0443 \u0438\u0437\u043c\u0435\u0440\u0435\u043d\u0438\u044f:", None))
        self.label_2.setText(QCoreApplication.translate("Dialog", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e", None))
        self.label_3.setText(QCoreApplication.translate("Dialog", u"\u041a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u044f", None))
        self.label_4.setText(QCoreApplication.translate("Dialog", u"\u041f\u0440\u043e\u0438\u0437\u0432\u043e\u0434\u0438\u0442\u0435\u043b\u044c", None))
        self.lineEdit_image.setPlaceholderText(QCoreApplication.translate("Dialog", u"\u0418\u0437\u043e\u0431\u0440\u0430\u0436\u0435\u043d\u0438\u0435", None))
        self.pushButton_image.setText(QCoreApplication.translate("Dialog", u"\u0412\u044b\u0431\u0440\u0430\u0442\u044c", None))
    # retranslateUi

