import sys

import dbconnect

from PySide6.QtWidgets import QDialog, QMainWindow, QApplication, QLineEdit
from PySide6.QtGui import QStandardItemModel, QStandardItem

from LoginWindow import Ui_Dialog as Ui_LoginWindow
from MainWindowAdmin import Ui_MainWindow as Ui_MainWindowAdmin
from MainWindowUser import Ui_MainWindow as Ui_MainWindowUser
from AddEditWindow import Ui_Dialog as Ui_AddEdit
from ProductWindow import Ui_Dialog as Ui_About
from CardWindow import Ui_Dialog as Ui_Cart

def check_login(login,password):
    conn = dbconnect.get_db_connect()
    with conn.cursor() as cursor:
        cursor.execute("SELECT id FROM users WHERE login = %s AND password = %s",
                       (login, password))
        result = cursor.fetchone()
        conn.close()
        return result is not None

def login():
    global win, main, ui_main

    name = ui.lineEdit_login.text()
    password = ui.lineEdit_password.text()

    if name == "admin":
        win, ui_main = "admin", Ui_MainWindowAdmin()
    elif check_login(name, password):
        win, ui_main = "user", Ui_MainWindowUser()
    else:
        return

    main = QMainWindow()
    ui_main.setupUi(main)
    window.close()

    ui_main.pushButton_logout.clicked.connect(logout)
    ui_main.pushButton_about.clicked.connect(
        lambda: open_product(ui_main.tableView)
    )

    if win == "admin":
        ui_main.pushButton_add.clicked.connect(add_product)
        ui_main.pushButton_edit.clicked.connect(edit_product)
        ui_main.pushButton_delete.clicked.connect(delete_product)

    if win == "user":
        ui_main.pushButton_basket.clicked.connect(open_basket)

    load_products()
    main.show()

def get_products():
    conn = dbconnect.get_db_connect()
    with conn.cursor() as cursor:
        cursor.execute("SELECT id, title, description, price, brand FROM products")
        products = cursor.fetchall()
        conn.close()
        return products

def load_products():
    model = QStandardItemModel()
    model.setHorizontalHeaderLabels(
        ["ID", "Название", "Описание", "Цена", "Бренд"]
    )

    for product in get_products():
        model.appendRow([QStandardItem(str(x)) for x in product])
        ui_main.tableView.setModel(model)

def get_product(product_id):
    conn = dbconnect.get_db_connect()
    with conn.cursor() as cursor:
        cursor.execute("SELECT id, title, description, price, brand, unit, quantity, category_id, supplier_id FROM products WHERE id = %s",
                       (product_id))
        product = cursor.fetchone()
        conn.close()
        return product

def add_product():
    global form, form_ui, editing_id
    editing_id = None
    show_form()

def show_form(product=None):
    global form, form_ui

    form = QDialog()
    form_ui = Ui_AddEdit()
    form_ui.setupUi(form)

    for category in dbconnect.get_categories():
        form_ui.comboBox_category.addItem(category[1], category[0])
        
    for supplier in dbconnect.get_suppliers():
        form_ui.comboBox_category_2.addItem(supplier[1], supplier[0])

    if product:
        form_ui.lineEdit_title.setText(str(product[1]))
        form_ui.lineEdit_description.setText(str(product[2]))
        form_ui.lineEdit_price.setText(str(product[3]))
        form_ui.lineEdit_brand.setText(str(product[4]))
        form_ui.lineEdit_unit.setText(str(product[5]))
        form_ui.spinBox_quantity.setValue(int(product[7]))
        form_ui.comboBox_category.setCurrentIndex(
            form_ui.comboBox_category_2.findData(product[8])
        )

    form_ui.pushButton_login.clicked.connect(save_product)
    form.show()


def edit_product():
    global editing_id

    rows = ui_main.tableView.selectionModel().selectedRows()

    if not rows:
        return

    editing_id = ui_main.tableView.model().item(rows[0].row(), 0).text()
    show_form(get_product (editing_id))

def save_product():
    values = (
        form_ui.lineEdit_title.text(),
        form_ui.lineEdit_description.text(),
        form_ui.lineEdit_price.text(),
        form_ui.lineEdit_brand.text(),
        form_ui.lineEdit_unit.text(),
        form_ui.spinBox_quantity.value(),
        form_ui.comboBox_category_2.currentData(),
        form_ui.comboBox_category.currentData()
    )

    conn = dbconnect.get_db_connect()
    with conn.cursor() as cursor:
        if editing_id is None:
            cursor.execute("INSERT INTO products (title, description, price, brand, unit, quantity, category_id, supplier_id) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)", values)
        else:
            cursor.execute("UPDATE products SET title = %s, description =%s, price = %s, brand = %s, unit = %s, quantity = %s, supplier_id = %s, category_id = %s WHERE id = %s",
                           values + (editing_id,))
        conn.commit()
        conn.close()
    form.close()
    load_products()


def logout():
    main.close()
    window.show()

def delete_product():
    rows = ui_main.tableView.selectionModel().selectedRows()

    if not rows:
        return
    
    product_id = ui_main.tableView.model().item(rows[0].row(), 0).text()

    conn = dbconnect.get_db_connect()
    with conn.cursor() as cursor:
        cursor.execute("DELETE FROM products WHERE id = %s", (product_id,))

        conn.commit()
        conn.close()

    load_products()

def open_product(view):
    rows = view.selectionModel().selectedRows()

    if not rows:
        return
    
    product_id = view.model().item(rows[0].row(), 0).text()
    p = get_product(product_id)

    global about, about_ui

    about = QDialog()
    about_ui = Ui_About()
    about_ui.setupUi(about)

    about_ui.label_title.setText(str(p[1]))
    about_ui.label_description.setText(str(p[2]))
    about_ui.label_brand.setText(str(p[4]))
    about_ui.label_price.setText(str(p[3]))
    about_ui.label_category.setText(str(p[7]))
    about_ui.label_supplier.setText(str(p[8]))

    about.show()

def open_basket():
    global basket, basket_ui

    basket = QDialog()
    basket_ui = Ui_Cart()
    basket_ui.setupUi(basket)

    basket.show()

if __name__ == '__main__':
    app = QApplication(sys.argv)

    window = QDialog()
    ui = Ui_LoginWindow()
    ui.setupUi(window)

    ui.lineEdit_password.setEchoMode(QLineEdit.EchoMode.Password)
    ui.pushButton_login.clicked.connect(login)

    window.show()
    sys.exit(app.exec())