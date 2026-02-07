from flask import Flask
import os
import psycopg2
import time

app = Flask(__name__)

@app.route('/')
def home():
    conn = psycopg2.connect(
        host="db",
        database="testdb",
        user="postgres",
        password="password"
    )
    return "<h1>V&V Lab 1: Environment Status: ONLINE</h1><p>Database Connected!</p>"

@app.route('/healtcheck') 
def health():
    return {"status": "up"}, 200

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)