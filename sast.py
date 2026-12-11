import sqlite3
import subprocess
import ipaddress
from flask import Flask, request, abort

app = Flask(__name__)

@app.route("/usuario")
def obtener_usuario():
    username = request.args.get("username", "")
    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()
    # Consulta parametrizada: el input nunca se interpreta como SQL
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    resultado = cursor.fetchall()
    conn.close()
    return str(resultado)

@app.route("/ping")
def hacer_ping():
    ip = request.args.get("ip", "")
    # Validar que sea una IP real
    try:
        ip = str(ipaddress.ip_address(ip))
    except ValueError:
        abort(400, "IP no válida")
    # Lista de argumentos y sin shell=True
    resultado = subprocess.check_output(["ping", "-c", "1", ip])
    return resultado

if __name__ == "__main__":
    app.run(debug=False)