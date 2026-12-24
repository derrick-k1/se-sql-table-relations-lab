# STEP 0

# SQL Library and Pandas Library
import sqlite3
import pandas as pd

# Connect to the database
conn = sqlite3.connect('data.sqlite')

pd.read_sql("""SELECT * FROM sqlite_master""", conn)

# STEP 1
# First and last names for employees in the Boston office
df_boston = pd.read_sql("""
    SELECT e.firstName, e.lastName
    FROM employees e
    JOIN offices o USING (officeCode)
    WHERE o.city = 'Boston'
""", conn)

# STEP 2
# Check if any offices have zero employees
df_zero_emp = pd.read_sql("""
    SELECT o.officeCode, o.city, COUNT(e.employeeNumber) AS n_employees
    FROM offices o
    LEFT JOIN employees e USING (officeCode)
    GROUP BY o.officeCode
    HAVING n_employees = 0
""", conn)

# STEP 3
# All employees with their office city and state (if assigned)
df_employee = pd.read_sql("""
    SELECT e.firstName, e.lastName, o.city, o.state
    FROM employees e
    LEFT JOIN offices o USING (officeCode)
    ORDER BY e.firstName, e.lastName
""", conn)

# STEP 4
# Customers who have not placed any orders, sorted by last name
df_contacts = pd.read_sql("""
    SELECT c.contactFirstName, c.contactLastName, c.phone, c.salesRepEmployeeNumber
    FROM customers c
    LEFT JOIN orders o USING (customerNumber)
    WHERE o.orderNumber IS NULL
    ORDER BY c.contactLastName
""", conn)

# STEP 5
# Customer payments sorted descending by numeric amount
df_payment = pd.read_sql("""
    SELECT c.contactFirstName, c.contactLastName, p.amount, p.paymentDate
    FROM customers c
    JOIN payments p USING (customerNumber)
    ORDER BY CAST(p.amount AS FLOAT) DESC
""", conn)

# STEP 6
# Replace None with your code
df_credit = None

# STEP 7
# Replace None with your code
df_product_sold = None

# STEP 8
# Replace None with your code
df_total_customers = None

# STEP 9
# Replace None with your code
df_customers = None

# STEP 10
# Replace None with your code
df_under_20 = None

conn.close()
