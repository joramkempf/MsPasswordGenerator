from flask import Flask, render_template_string
import random
import string

app = Flask(__name__)

def generate_password():
    upper = random.choice(string.ascii_uppercase)
    lower = ''.join(random.choices(string.ascii_lowercase, k=2))
    digits = ''.join(random.choices(string.digits, k=5))
    password = upper + lower + digits
    return password

@app.route('/')
def home():
    password = generate_password()
    return render_template_string('''
        <!doctype html>
        <html lang="en">
          <head>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1, shrink-to-fit=no">
            <title>Passwortgenerator</title>
          </head>
          <body>
            <div style="text-align: center; margin-top: 50px;">
              <h1>Generiertes Passwort</h1>
              <p>{{ password }}</p>
              <button onclick="window.location.reload();">Neues Passwort generieren</button>
            </div>
          </body>
        </html>
    ''', password=password)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
