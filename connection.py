from flask import Flask, render_template, request, redirect, url_for, make_response
from datetime import datetime
from fpdf import FPDF
import mysql.connector
from io import BytesIO

app = Flask(__name__)

# Konfigurasi Database
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'apotek_resep_rifqi'
}

def get_db_connection():
    return mysql.connector.connect(**db_config)


@app.route('/')
def login():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        "INSERT INTO user_rifqi (username_rifqi,password_rifqi)"
    )
    cursor.execute(query)
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('login_rifqi.html')


if __name__ == '__main__':
    app.run(debug=True)