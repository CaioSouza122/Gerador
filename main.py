#criando o script para o gerador de senha
from flask import (
    Flask, render_template, request,
    redirect, url_for, flash, get_flashed_messages
)
import os
import random
import string
from secrets import token_hex

app = Flask(__name__, static_folder='static', static_url_path='/static')
# use an environment variable for the secret key in production; fall back to a
# randomly generated value during development so the app still runs.
app.secret_key = os.environ.get('SECRET_KEY', token_hex(16))  # necessário para flash

@app.route('/')
def index():
    # consome a mensagem “password” se existir, ficando vazia no próximo reload
    msgs = get_flashed_messages()
    password = msgs[0] if msgs else ''
    return render_template('index.html', password=password)

@app.route('/generate', methods=['POST'])
def generate():
    length = int(request.form['length'])
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))

    flash(password)                 # guarda para a próxima GET
    return redirect(url_for('index'))  # redireciona (PRG)

if __name__ == '__main__':
    app.run(debug=True)