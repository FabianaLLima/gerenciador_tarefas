from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        titulo = request.form['titulo']
        descricao = request.form['descricao']
        data = request.form['data']

        # Salvar no banco
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute('INSERT INTO tarefas (titulo, descricao, data) VALUES (?, ?, ?)',
                       (titulo, descricao, data))
        conn.commit()
        conn.close()

        return redirect('/')

    # Buscar todas as tarefas do banco
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('SELECT id, titulo, descricao, data FROM tarefas')
    tarefas = cursor.fetchall()
    conn.close()

    return render_template('index.html', tarefas=tarefas)