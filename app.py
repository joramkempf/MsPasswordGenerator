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
            <!-- ===== BESTEHEND: Passwortgenerator ===== -->
            <div style="text-align: center; margin-top: 50px;">
              <h1>Generiertes Passwort</h1>
              <p id="password-display" style="font-size: 24px; font-weight: bold; font-family: monospace;">---</p>
              <button onclick="generatePassword()">Neues Passwort generieren</button>
            </div>

            <hr style="margin: 40px auto; width: 60%;">

            <!-- ===== NEU: Passphrasen-Generator ===== -->
            <div style="text-align: center;">
              <h1>Deutsche Passphrase</h1>
              <p id="passphrase-display" style="font-size: 24px; font-weight: bold; font-family: monospace;">---</p>
              <p id="passphrase-info" style="color: #666; font-size: 14px;"></p>

              <div style="display: inline-block; text-align: left; margin-bottom: 15px;">
                <label>Anzahl Wörter:
                  <select id="pp-words">
                    <option>3</option><option selected>4</option><option>5</option><option>6</option>
                  </select>
                </label><br>
                <label>Trennzeichen:
                  <select id="pp-separator">
                    <option value="-" selected>Bindestrich ( - )</option>
                    <option value=".">Punkt ( . )</option>
                    <option value="_">Unterstrich ( _ )</option>
                    <option value=" ">Leerzeichen</option>
                    <option value="">keines</option>
                  </select>
                </label><br>
                <label><input type="checkbox" id="pp-capitalize" checked> Wörter großschreiben</label><br>
                <label><input type="checkbox" id="pp-digit"> Ziffer an ein Wort anhängen</label>
              </div><br>
              <button id="pp-button" onclick="generatePassphrase()" disabled>Neue Passphrase generieren</button>
            </div>

            <script>
              // Kryptografisch sicherer Zufall (ohne Modulo-Bias)
              function secureRandomInt(max) {
                const limit = Math.floor(0x100000000 / max) * max;
                const buf = new Uint32Array(1);
                do { crypto.getRandomValues(buf); } while (buf[0] >= limit);
                return buf[0] % max;
              }

              // ---------- BESTEHEND: Passwortgenerator ----------
              function generatePassword() {
                const upperChars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
                const lowerChars = "abcdefghijklmnopqrstuvwxyz";
                const digitChars = "0123456789";

                // 1 Großbuchstabe
                let upper = upperChars.charAt(secureRandomInt(upperChars.length));

                // 2 Kleinbuchstaben
                let lower = "";
                for (let i = 0; i < 2; i++) {
                  lower += lowerChars.charAt(secureRandomInt(lowerChars.length));
                }

                // 5 Zahlen
                let digits = "";
                for (let i = 0; i < 5; i++) {
                  digits += digitChars.charAt(secureRandomInt(digitChars.length));
                }

                const password = upper + lower + digits;
                document.getElementById('password-display').innerText = password;
              }

              // ---------- NEU: Passphrasen-Generator (komplett clientseitig) ----------
              let wordlist = [];

              async function loadWordlist() {
                const info = document.getElementById('passphrase-info');
                info.textContent = 'Lade Wortliste ...';
                try {
                  const res = await fetch('/static/wordlist_de.txt');
                  if (!res.ok) throw new Error('HTTP ' + res.status);
                  const text = await res.text();
                  const seen = new Set();
                  for (const line of text.split(/\\r?\\n/)) {
                    const t = line.trim();
                    if (!t || t.startsWith('#')) continue;
                    // unterstützt auch das Diceware-Format "11111 wort"
                    seen.add(t.split(/\\s+/).pop().toLowerCase());
                  }
                  wordlist = [...seen];
                  if (wordlist.length < 1000) throw new Error('Wortliste zu klein');
                  document.getElementById('pp-button').disabled = false;
                  info.textContent = '';
                  generatePassphrase();
                } catch (e) {
                  info.textContent = 'Wortliste konnte nicht geladen werden: ' + e.message;
                }
              }

              function generatePassphrase() {
                if (!wordlist.length) return;
                const n = parseInt(document.getElementById('pp-words').value, 10);
                const sep = document.getElementById('pp-separator').value;
                const capitalize = document.getElementById('pp-capitalize').checked;
                const appendDigit = document.getElementById('pp-digit').checked;

                let words = [];
                for (let i = 0; i < n; i++) {
                  words.push(wordlist[secureRandomInt(wordlist.length)]);
                }
                if (capitalize) {
                  words = words.map(w => w.charAt(0).toUpperCase() + w.slice(1));
                }

                let entropy = n * Math.log2(wordlist.length);
                if (appendDigit) {
                  const idx = secureRandomInt(n);
                  words[idx] += secureRandomInt(10);
                  entropy += Math.log2(n) + Math.log2(10);
                }

                document.getElementById('passphrase-display').textContent = words.join(sep);
                document.getElementById('passphrase-info').textContent =
                  `≈ ${entropy.toFixed(1)} Bit Entropie (Wortliste: ${wordlist.length} Wörter)`;
              }

              window.onload = function () {
                generatePassword();
                loadWordlist();
              };
            </script>
          </body>
        </html>
    ''')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)