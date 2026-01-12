from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/')
def home():
    return render_template_string('''
        <!doctype html>
        <html lang="de">
          <head>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <title>Passwortgenerator (Client-Side)</title>
          </head>
          <body>
            <div style="text-align: center; margin-top: 50px;">
              <h1>Generiertes Passwort</h1>
              <p id="password-display" style="font-size: 24px; font-weight: bold; font-family: monospace;">---</p>
              <button onclick="generatePassword()">Neues Passwort generieren</button>
            </div>

            <script>
              function generatePassword() {
                const upperChars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
                const lowerChars = "abcdefghijklmnopqrstuvwxyz";
                const digitChars = "0123456789";

                // 1 Großbuchstabe
                let upper = upperChars.charAt(Math.floor(Math.random() * upperChars.length));
                
                // 2 Kleinbuchstaben
                let lower = "";
                for (let i = 0; i < 2; i++) {
                  lower += lowerChars.charAt(Math.floor(Math.random() * lowerChars.length));
                }

                // 5 Zahlen
                let digits = "";
                for (let i = 0; i < 5; i++) {
                  digits += digitChars.charAt(Math.floor(Math.random() * digitChars.length));
                }

                const password = upper + lower + digits;
                document.getElementById('password-display').innerText = password;
              }

              // Passwort direkt beim ersten Laden generieren
              window.onload = generatePassword;
            </script>
          </body>
        </html>
    ''')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)