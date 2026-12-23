import streamlit as st
import pandas as pd
from database import *

create_table()

st.title("Employee Record System")

menu = ["Add", "View", "Update", "Delete"]
choice = st.sidebar.selectbox("Menu", menu)

# ADD
if choice == "Add":
    st.subheader("Add Employee")

    emp_id = st.number_input("Employee ID", min_value=1, step=1, key="add_id")
    name = st.text_input("Name", key="add_name")
    age = st.number_input("Age", min_value=18, step=1, key="add_age")
    department = st.text_input("Department", key="add_dept")
    salary = st.number_input("Salary", min_value=0.0, key="add_sal")

    if st.button("Add Employee"):
        if search_employee(emp_id):
            st.error("Ee Employee ID already undi! Vere ID ivvandi.")
        else:
            add_employee(emp_id, name, age, department, salary)
            st.success("Employee Added Successfully!")

# VIEW
elif choice == "View":
    st.subheader("Employee Records")

    result = view_all()

    if result:
        df = pd.DataFrame(result,
                          columns=["ID", "Name", "Age", "Department", "Salary"])
        st.dataframe(df)
    else:
        st.warning("No Records Found")

# UPDATE
elif choice == "Update":
    st.subheader("Update Employee")

    emp_id = st.number_input("Enter Employee ID", min_value=1, step=1, key="upd_id")

    employee = search_employee(emp_id)

    if employee:
        name = st.text_input("Name", employee[1], key="upd_name")
        age = st.number_input("Age", value=employee[2], key="upd_age")
        department = st.text_input("Department", employee[3], key="upd_dept")
        salary = st.number_input("Salary", value=float(employee[4]), key="upd_sal")

        if st.button("Update"):
            update_employee(emp_id, name, age, department, salary)
            st.success("Updated Successfully")
    else:
        st.warning("Employee Not Found")

# DELETE
elif choice == "Delete":
    st.subheader("Delete Employee")

    emp_id = st.number_input("Employee ID", min_value=1, step=1, key="del_id")

    if st.button("Delete"):
        delete_employee(emp_id)
        st.success("Deleted Successfully")
