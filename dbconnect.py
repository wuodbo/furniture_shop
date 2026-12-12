import pymysql

def get_db_connect():
    return pymysql.connect(
        host='localhost',
        port=8889,
        user='root',
        password='root',
        database='furniture_shop'
    )

def set_role():
    conn = get_db_connect()
    with conn.cursor() as cursor:
        sql = "INSERT INTO roles (role) VALUES (%s)"
        values = ('admin2')
        cursor.execute(sql, values)
    conn.commit()
    conn.close()

def get_categories():
    conn = get_db_connect()
    with conn.cursor() as cursor:
        cursor.execute("SELECT id, category FROM categories")
        categories = cursor.fetchall()
        conn.close()
    return categories

def get_suppliers():
    conn = get_db_connect()
    with conn.cursor() as cursor:
        cursor.execute("SELECT id, supplier FROM suppliers")
        suppliers = cursor.fetchall()
        conn.close()
    return suppliers
 
# set_role()
