from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Database initialization function
def init_db():
    conn = sqlite3.connect('todo.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            completed_at TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

# Initialize database
init_db()

# Helper function to get database connection
def get_db_connection():
    conn = sqlite3.connect('todo.db')
    conn.row_factory = sqlite3.Row
    return conn

# Home route - Show all tasks
@app.route('/')
def index():
    conn = get_db_connection()
    tasks = conn.execute('SELECT * FROM tasks ORDER BY status, created_at DESC').fetchall()
    conn.close()
    return render_template('index.html', tasks=tasks)

# Add new task
@app.route('/add', methods=['POST'])
def add_task():
    title = request.form['title']
    description = request.form.get('description', '')
    
    if title:
        conn = get_db_connection()
        conn.execute('INSERT INTO tasks (title, description) VALUES (?, ?)', 
                    (title, description))
        conn.commit()
        conn.close()
    
    return redirect(url_for('index'))

# Update task status
@app.route('/update/<int:task_id>', methods=['POST'])
def update_task(task_id):
    action = request.form['action']
    
    conn = get_db_connection()
    
    if action == 'complete':
        conn.execute('UPDATE tasks SET status = ?, completed_at = CURRENT_TIMESTAMP WHERE id = ?', 
                    ('completed', task_id))
    elif action == 'pending':
        conn.execute('UPDATE tasks SET status = ? WHERE id = ?', 
                    ('pending', task_id))
    elif action == 'delete':
        conn.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
    
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

# Edit task
@app.route('/edit/<int:task_id>', methods=['GET', 'POST'])
def edit_task(task_id):
    conn = get_db_connection()
    
    if request.method == 'POST':
        title = request.form['title']
        description = request.form.get('description', '')
        
        conn.execute('UPDATE tasks SET title = ?, description = ? WHERE id = ?',
                    (title, description, task_id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    
    task = conn.execute('SELECT * FROM tasks WHERE id = ?', (task_id,)).fetchone()
    conn.close()
    
    if task is None:
        return redirect(url_for('index'))
    
    return render_template('edit.html', task=task)

if __name__ == '__main__':
    app.run(debug=True)