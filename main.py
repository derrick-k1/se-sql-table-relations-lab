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
# Employees whose customers average over 90k credit limit
df_credit = pd.read_sql("""
    SELECT e.employeeNumber, e.firstName, e.lastName, COUNT(c.customerNumber) AS numcustomers
    FROM employees e
    JOIN customers c ON e.employeeNumber = c.salesRepEmployeeNumber
    GROUP BY e.employeeNumber
    HAVING AVG(c.creditLimit) > 90000
    ORDER BY numcustomers DESC
""", conn)

# STEP 7
# Product order counts and total units sold, sorted highest to lowest
df_product_sold = pd.read_sql("""
    SELECT p.productName, COUNT(od.orderNumber) AS numorders, SUM(od.quantityOrdered) AS totalunits
    FROM products p
    JOIN orderdetails od USING (productCode)
    GROUP BY p.productCode
    ORDER BY totalunits DESC
""", conn)

# STEP 8
# Distinct customers per product, sorted by highest number of purchasers
df_total_customers = pd.read_sql("""
    SELECT p.productName, p.productCode, COUNT(DISTINCT o.customerNumber) AS numpurchasers
    FROM products p
    JOIN orderdetails od USING (productCode)
    JOIN orders o USING (orderNumber)
    GROUP BY p.productCode
    ORDER BY numpurchasers DESC
""", conn)

# STEP 9
# Number of customers per office
df_customers = pd.read_sql("""
    SELECT o.officeCode, o.city, COUNT(c.customerNumber) AS n_customers
    FROM offices o
    JOIN employees e USING (officeCode)
    JOIN customers c ON e.employeeNumber = c.salesRepEmployeeNumber
    GROUP BY o.officeCode
""", conn)

# STEP 10
# Employees who sold products ordered by fewer than 20 distinct customers
df_under_20 = pd.read_sql("""
    SELECT DISTINCT e.employeeNumber, e.firstName, e.lastName, off.city, off.officeCode
    FROM employees e
    JOIN offices off USING (officeCode)
    JOIN customers c ON e.employeeNumber = c.salesRepEmployeeNumber
    JOIN orders o USING (customerNumber)
    JOIN orderdetails od USING (orderNumber)
    WHERE od.productCode IN (
        SELECT productCode
        FROM orderdetails
        JOIN orders USING (orderNumber)
        GROUP BY productCode
        HAVING COUNT(DISTINCT customerNumber) < 20
    )
    ORDER BY e.lastName
""", conn)

conn.close()
