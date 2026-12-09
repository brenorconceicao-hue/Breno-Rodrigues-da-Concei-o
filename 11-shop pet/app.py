from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.context_processor
def atualizar_data():
    return {'anoAtual': datetime.now().year}

@app.route('/')
def index():
    return render_template('index.html')

@app.route("/sobre")
def sobre():
    return render_template("sobre.html")

if __name__ == '__main__':
    app.run(debug=True)

@app.route("/Produtos")
def produtos():
    return render_template("produtos.html")
