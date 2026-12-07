# INSTALAR UM PROGRAMA NO TERMINAL.
# pip install flask

from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')
# FUNÇAO PARA EXECUTAR O ARQUIVO PYTHON (app.py)
#  O ENDEREÇO DO SITE MUDOU PARA 127.0.0.1:5000/sobre
@app.route('/sobre')
def sobre():
    # CARREGOU A PAGINA SOBRE.HTML
    return render_template('sobre.html')

# FUNÇAO PARA EXECUTAR O ARQUIVO PYTHON (app.py)
@app.route('/servicos')
def servicos():
    # CARREGOU A PAGINA SERVICOS.HTML
    return render_template('servicos.html')

if __name__ == '__main__':
# FUNÇAO PARA EXECUTAR O ARQUIVO PYTHON (app.py)
    app.run(debug=True)
