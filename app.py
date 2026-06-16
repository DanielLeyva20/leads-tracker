from flask import Flask, render_template, request, redirect, url_for, flash
import pymysql
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'leads-secret-2025')

def get_db():
    return pymysql.connect(
        host=os.getenv('DB_HOST', 'localhost'),
        user=os.getenv('DB_USER', 'admin'),
        password=os.getenv('DB_PASSWORD', ''),
        database=os.getenv('DB_NAME', 'leads_db'),
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )

@app.route('/')
def index():
    conn = get_db()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM leads ORDER BY fecha_registro DESC")
            leads = cur.fetchall()
    finally:
        conn.close()
    return render_template('index.html', leads=leads)

@app.route('/register', methods=['POST'])
def register():
    nombre   = request.form.get('nombre_completo', '').strip()
    correo   = request.form.get('correo', '').strip()
    telefono = request.form.get('telefono', '').strip()
    interes  = request.form.get('interes', '').strip()

    if not nombre or not correo:
        flash('Nombre y correo son obligatorios.', 'error')
        return redirect(url_for('index'))

    conn = get_db()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO leads (nombre_completo, correo, telefono, interes) VALUES (%s, %s, %s, %s)",
                (nombre, correo, telefono, interes)
            )
        conn.commit()
        flash('¡Lead registrado exitosamente!', 'success')
    except pymysql.err.IntegrityError:
        flash('Ese correo ya está registrado.', 'error')
    finally:
        conn.close()

    return redirect(url_for('index'))

@app.route('/delete/<int:lead_id>', methods=['POST'])
def delete(lead_id):
    conn = get_db()
    try:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM leads WHERE id = %s", (lead_id,))
        conn.commit()
        flash('Lead eliminado.', 'success')
    finally:
        conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
