import sqlite3

conn = sqlite3.connect("employee.db", check_same_thread=False)
c = conn.cursor()

def create_table():
    c.execute("""
        CREATE TABLE IF NOT EXISTS employee(
            emp_id INTEGER PRIMARY KEY,
            name TEXT,
            age INTEGER,
            department TEXT,
            salary REAL
        )
    """)
    conn.commit()
def add_employee(emp_id, name, age, department, salary):
    c.execute("INSERT INTO employee VALUES(?,?,?,?,?)",
              (emp_id, name, age, department, salary))
    conn.commit()

def view_all():
    c.execute("SELECT * FROM employee")
    return c.fetchall()

def update_employee(emp_id, name, age, department, salary):
    c.execute("""
        UPDATE employee
        SET name=?, age=?, department=?, salary=?
        WHERE emp_id=?
    """, (name, age, department, salary, emp_id))
    conn.commit()

def delete_employee(emp_id):
    c.execute("DELETE FROM employee WHERE emp_id=?", (emp_id,))
    conn.commit()

def search_employee(emp_id):
    c.execute("SELECT * FROM employee WHERE emp_id=?", (emp_id,))
    return c.fetchone()