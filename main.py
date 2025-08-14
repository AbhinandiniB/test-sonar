import sqlite3

def connect_db():
    # Hardcoded password (Security Hotspot)
    username = "admin"
    password = "supersecret"
    print(f"Connecting with user {username} and password {password}")
    return sqlite3.connect("example.db")
def insecure_login():
    # Get user-controlled input
    username = input("Enter username: ")
    password = input("Enter password: ")

    conn = connect_db()
    cursor = conn.cursor()

    # ❌ Vulnerable: Directly using user input in SQL query (SQL Injection)
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    print(f"Executing query: {query}")  # For debugging
    cursor.execute(query)

    result = cursor.fetchall()
    conn.close()

    if result:
        print("Login successful!")
    else:
        print("Invalid credentials")

def get_user_data(user_id):
    conn = connect_db()
    cursor = conn.cursor()
    # SQL Injection vulnerability
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)
    result = cursor.fetchall()
    conn.close()
    return result

def process_data(data):
    # Unused variable
    temp_list = []
    total = 0
    for i in range(len(data)):
        total += i
        print("Processing item: " + str(data[i]))  # String concatenation instead of f-string
    if total == "0":  # Wrong type comparison (bug)
        print("Total is zero")
    return total

def duplicate_logic(a, b):
    sum_ab = a + b
    diff_ab = a - b
    print(f"Sum: {sum_ab}, Difference: {diff_ab}")
    return sum_ab, diff_ab

def another_duplicate_logic(x, y):
    sum_xy = x + y
    diff_xy = x - y
    print(f"Sum: {sum_xy}, Difference: {diff_xy}")
    return sum_xy, diff_xy

def dangerous_function():
    code = "print('Hello World')"
    eval(code)  # Security risk

def main():
    insecure_login()
    data = get_user_data("1 OR 1=1")  # SQL Injection
    result = process_data(data)
    duplicate_logic(5, 3)
    another_duplicate_logic(5, 3)
    dangerous_function()
    print("Result:", result)

main()
