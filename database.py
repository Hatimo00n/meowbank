import sqlite3

DATABASE = 'meowbank.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def get_user_by_username(username):
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
    conn.close()
    return user

def get_user_by_id(user_id):
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    conn.close()
    return user

def get_contacts():
    conn = get_db_connection()
    contacts = conn.execute('SELECT * FROM contacts').fetchall()
    conn.close()
    return contacts

def get_recent_transactions(username):
    conn = get_db_connection()
    transactions = conn.execute('SELECT * FROM transactions WHERE sender_username = ? ORDER BY id DESC LIMIT 10', (username,)).fetchall()
    conn.close()
    return transactions

def create_transaction(sender_username, recipient_name, amount, comment):
    conn = get_db_connection()
    conn.execute('INSERT INTO transactions (sender_username, recipient_name, amount, comment) VALUES (?, ?, ?, ?)',
                 (sender_username, recipient_name, amount, comment))
    conn.commit()
    conn.close()

def update_user_balance(username, new_balance):
    conn = get_db_connection()
    conn.execute('UPDATE users SET balance = ? WHERE username = ?', (new_balance, username))
    conn.commit()
    conn.close()

def get_all_users():
    conn = get_db_connection()
    users = conn.execute('SELECT * FROM users').fetchall()
    conn.close()
    return users

def get_all_transactions():
    conn = get_db_connection()
    transactions = conn.execute('SELECT * FROM transactions ORDER BY id DESC').fetchall()
    conn.close()
    return transactions

def search_transactions_vulnerable(search_term):
    conn = get_db_connection()
    # INTENTIONALLY VULNERABLE: SQL Injection demo in local lab environment
    # Using string concatenation instead of parameterized safe queries (?,)
    query = f"SELECT * FROM transactions WHERE comment LIKE '%{search_term}%'"
    try:
        results = conn.execute(query).fetchall()
    except sqlite3.Error as e:
        # Возвращаем ошибку прямо в интерфейс
        results = [{"comment": f"Database Error: {e}", "amount": 0}]
    conn.close()
    return results
