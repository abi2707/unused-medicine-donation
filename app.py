from flask import Flask, request, jsonify, send_from_directory
import sqlite3
import os

app = Flask(__name__)

# Function to create the databases and tables if they don't already exist
def create_databases():
    conn = sqlite3.connect('user_credentials.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        email TEXT NOT NULL,
        password TEXT NOT NULL,
        role TEXT NOT NULL
    )''')
    conn.commit()
    conn.close()

    conn = sqlite3.connect('buyer_orders.db')  # Database for buyer orders
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        buyer_name TEXT NOT NULL,
        medicine_name TEXT NOT NULL,
        quantity INTEGER NOT NULL
    )''')
    conn.commit()
    conn.close()

    conn = sqlite3.connect('donor_orders.db')  # Database for donor orders
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS donor_orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        donor_name TEXT NOT NULL,
        medicine_name TEXT NOT NULL,
        quantity INTEGER NOT NULL,
        donation_date TEXT NOT NULL,
        expiry_date TEXT NOT NULL
    )''')
    conn.commit()
    conn.close()

# Function to create blocked users table if it doesn't exist
def create_blocked_users_table():
    conn = sqlite3.connect('admin_blocked.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS blocked_users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        email TEXT NOT NULL
    )''')
    conn.commit()
    conn.close()

# Route to store user credentials
@app.route('/store_credentials', methods=['POST'])
def store_credentials():
    data = request.json
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')
    role = data.get('role')  # Get role from the request data

    if store_user_credentials(username, email, password, role):  # Pass role to function
        return jsonify({"message": "User credentials stored successfully."}), 200
    else:
        return jsonify({"message": "Error storing user credentials."}), 400

# Function to insert new user credentials into the database
def store_user_credentials(username, email, password, role):
    conn = sqlite3.connect('user_credentials.db')
    cursor = conn.cursor()

    try:
        cursor.execute("INSERT INTO users (username, email, password, role) VALUES (?, ?, ?, ?)", 
                       (username, email, password, role))  # Include role here
        conn.commit()
        return True
    except sqlite3.Error as e:
        print(f"SQLite error while storing user credentials: {e}")
        return False
    finally:
        conn.close()

# Route to store buyer order
@app.route('/store_buyer_order', methods=['POST'])
def store_buyer_order():
    data = request.json
    buyer_name = data.get('buyer_name')
    medicine_name = data.get('medicine_name')
    quantity = data.get('quantity')

    if store_order(buyer_name, medicine_name, quantity):
        return jsonify({"message": "Order stored successfully."}), 200
    else:
        return jsonify({"message": "Error storing order."}), 400

# Function to insert new buyer order into the database
def store_order(buyer_name, medicine_name, quantity):
    conn = sqlite3.connect('buyer_orders.db')
    cursor = conn.cursor()

    try:
        cursor.execute("INSERT INTO orders (buyer_name, medicine_name, quantity) VALUES (?, ?, ?)", 
                       (buyer_name, medicine_name, quantity))
        conn.commit()
        return True
    except sqlite3.Error as e:
        print(f"SQLite error while storing buyer order: {e}")
        return False
    finally:
        conn.close()

# Route to store donor order
@app.route('/store_donor_order', methods=['POST'])
def store_donor_order():
    data = request.json
    donor_name = data.get('donor_name')
    medicine_name = data.get('medicine_name')
    quantity = data.get('quantity')
    donation_date = data.get('donation_date')
    expiry_date = data.get('expiry_date')

    # Add extra check to ensure that the values are present and valid
    if donor_name and medicine_name and quantity and donation_date and expiry_date:
        if store_donor_order_in_db(donor_name, medicine_name, quantity, donation_date, expiry_date):
            return jsonify({"message": "Thanks for donation, you saved lives"}), 200
        else:
            return jsonify({"message": "Error placing donation."}), 400
    else:
        return jsonify({"message": "Missing or invalid data."}), 400

# Function to insert new donor order into the database
def store_donor_order_in_db(donor_name, medicine_name, quantity, donation_date, expiry_date):
    conn = sqlite3.connect('donor_orders.db')
    cursor = conn.cursor()

    try:
        cursor.execute("INSERT INTO donor_orders (donor_name, medicine_name, quantity, donation_date, expiry_date) VALUES (?, ?, ?, ?, ?)", 
                       (donor_name, medicine_name, quantity, donation_date, expiry_date))
        conn.commit()
        return True
    except sqlite3.Error as e:
        print(f"SQLite error while inserting donor order: {e}")
        return False
    finally:
        conn.close()

# Function to block a user and save to the database
def block_user(username, email):
    conn = sqlite3.connect('admin_blocked.db')
    cursor = conn.cursor()

    try:
        cursor.execute("INSERT INTO blocked_users (username, email) VALUES (?, ?)", (username, email))
        conn.commit()
        print(f"User {username} blocked successfully.")
        return True
    except sqlite3.Error as e:
        print(f"SQLite error while blocking user: {e}")
        return False
    finally:
        conn.close()

# Route to block a user
@app.route('/block_user', methods=['POST'])
def block_user_route():
    data = request.json
    print("Received data for blocking user:", data)  # Debugging statement
    username = data.get('username')
    email = data.get('email')

    if not username or not email:
        print("Username or email is missing")  # Debugging statement
        return jsonify({"message": "Username or email is missing."}), 400

    if block_user(username, email):
        return jsonify({"message": "User is blocked."}), 200
    else:
        return jsonify({"message": "Error storing in the database."}), 400

# Static file serving (for HTML or static resources)
@app.route('/<path:filename>')
def serve_static(filename):
    return send_from_directory(os.path.join(app.root_path, 'static'), filename)

if __name__ == "__main__":
    create_databases()  # Create existing databases and tables
    create_blocked_users_table()  # Create the blocked users table
    app.run(debug=True)
