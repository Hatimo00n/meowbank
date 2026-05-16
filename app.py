from flask import Flask, render_template, request, redirect, url_for, session
import database
import os

app = Flask(__name__)
# Секретный ключ для подписи сессий (кук). 
app.secret_key = 'super_secret_cat_key_1337'

@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')
        
        user = database.get_user_by_username(username)
        
        # Простая проверка пароля 
        if user and user['password'] == password:
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['role'] = user['role']
            return redirect(url_for('dashboard'))
        else:
            error = 'Invalid username or password'
            
    return render_template('login.html', error=error)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
        
    user = database.get_user_by_id(session['user_id'])
    transactions = database.get_recent_transactions(user['username'])
    
    return render_template('dashboard.html', 
                           username=user['username'], 
                           balance=user['balance'], 
                           transactions=transactions)

@app.route('/transfer', methods=['GET', 'POST'])
def transfer():
    if 'user_id' not in session:
        return redirect(url_for('login'))
        
    user = database.get_user_by_id(session['user_id'])
    contacts = database.get_contacts()
    success = None
    error = None
    
    # Намеренно не генерируем и не проверяем анти-CSRF токены.
    # Любой сторонний сайт сможет отправить POST-запрос от имени залогиненного кота.
    
    if request.method == 'POST':
        recipient_slug = request.form.get('recipient_slug', '')
        amount_str = request.form.get('amount', '0')
        comment = request.form.get('comment', '')
        
        try:
            amount = int(amount_str)
        except ValueError:
            amount = 0
        
        if amount > 0 and amount <= user['balance']:
            # Ищем красивое имя контакта по его slug, если не нашли — берем сам slug
            recipient_name = next((c['name'] for c in contacts if c['slug'] == recipient_slug), recipient_slug)
            
            new_balance = user['balance'] - amount
            database.update_user_balance(user['username'], new_balance)
            database.create_transaction(user['username'], recipient_name, amount, comment)
            
            success = f"Successfully transferred {amount} CatCoins!"
            user = database.get_user_by_id(session['user_id']) # Обновляем баланс для отображения
        else:
            error = "Invalid amount or insufficient funds."

    return render_template('transfer.html', 
                           username=user['username'], 
                           balance=user['balance'], 
                           contacts=contacts, 
                           success=success, 
                           error=error)

@app.route('/api-result', methods=['GET'])
def api_result():
    if 'user_id' not in session:
        return redirect(url_for('login'))
        
    search_query = request.args.get('search', '')
    raw_message = request.args.get('message', '')
    
    # Демонстрация SQL Injection (метод внутри database.py уязвим)
    results = database.search_transactions_vulnerable(search_query) if search_query else []
    
    # Переменная 'raw_message' передается в шаблон как есть.
    
    return render_template('api_result.html', 
                           username=session['username'],
                           search=search_query,
                           results=results,
                           raw_message=raw_message)

@app.route('/csrf-demo')
def csrf_demo():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('csrf_demo.html', username=session['username'])

@app.route('/admin')
def admin():
    if 'user_id' not in session:
        return redirect(url_for('login'))
        
    # Мы проверили, что пользователь залогинен, но забыли проверить его роль!
    # Код ДОЛЖЕН быть таким: if session.get('role') != 'admin': return "Access Denied"
    # Из-за этой ошибки любой юзер (danil, tima, milana) имеет доступ к админке.
    
    users = database.get_all_users()
    transactions = database.get_all_transactions()
    
    return render_template('admin.html', 
                           username=session['username'],
                           role=session.get('role', 'user'),
                           users=users,
                           transactions=transactions)

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
