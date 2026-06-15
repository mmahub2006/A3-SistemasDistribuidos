from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

def conectar():
    return sqlite3.connect('database.db')

@app.route('/tarefas', methods=['GET'])
def listar():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tarefas")
    tarefas = cursor.fetchall()

    resultado = []

    for t in tarefas:
        resultado.append({
            "id": t[0],
            "titulo": t[1],
            "descricao": t[2],
            "status": t[3]
        })

    conn.close()
    return jsonify(resultado)

@app.route('/tarefas', methods=['POST'])
def criar():
    dados = request.json

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO tarefas (titulo, descricao, status) VALUES (?, ?, ?)",
        (dados['titulo'], dados['descricao'], dados['status'])
    )

    conn.commit()
    conn.close()

    return jsonify({"mensagem": "Tarefa criada"}), 201

@app.route('/tarefas/<int:id>', methods=['PUT'])
def atualizar(id):
    dados = request.json

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tarefas SET titulo=?, descricao=?, status=? WHERE id=?",
        (dados['titulo'], dados['descricao'], dados['status'], id)
    )

    conn.commit()
    conn.close()

    return jsonify({"mensagem": "Atualizada"})

@app.route('/tarefas/<int:id>', methods=['DELETE'])
def excluir(id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM tarefas WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return jsonify({"mensagem": "Excluída"})

if __name__ == '__main__':
    app.run(debug=True)