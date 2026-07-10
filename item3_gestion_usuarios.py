#!/usr/bin/env python3

import pyotp
import sqlite3
import hashlib
import uuid

from flask import Flask, request

app = Flask(__name__)
db_name = 'test.db'




USUARIOS_GRUPO = [
    {"username": "Nicolas", "password": "Clave123"},
    {"username": "Jeremy", "password": "Clave123"},
]


@app.route('/')
def index():
    return 'Welcome to the hands-on lab for an evolution of password systems!'




@app.route('/signup/v1', methods=['POST'])
def signup_v1():
    conn = sqlite3.connect(db_name)
    c = conn.cursor()

    c.execute('''CREATE TABLE IF NOT EXISTS USER_PLAIN
           (USERNAME  TEXT    PRIMARY KEY NOT NULL,
            PASSWORD  TEXT    NOT NULL);''')
    conn.commit()

    try:
        c.execute(
            "INSERT INTO USER_PLAIN (USERNAME, PASSWORD) VALUES (?, ?)",
            (request.form['username'], request.form['password'])
        )
        conn.commit()

    except sqlite3.IntegrityError:
        conn.close()
        return "username has been registered."

    print('username:', request.form['username'],
          'password:', request.form['password'])

    conn.close()
    return "signup success"


def verify_plain(username, password):
    conn = sqlite3.connect(db_name)
    c = conn.cursor()

    c.execute(
        "SELECT PASSWORD FROM USER_PLAIN WHERE USERNAME = ?",
        (username,)
    )

    records = c.fetchone()
    conn.close()

    if not records:
        return False

    return records[0] == password


@app.route('/login/v1', methods=['GET', 'POST'])
def login_v1():
    if request.method == 'POST':
        if verify_plain(request.form['username'], request.form['password']):
            return 'login success'
        return 'Invalid username/password'

    return 'Invalid Method'




@app.route('/signup/v2', methods=['POST'])
def signup_v2():
    conn = sqlite3.connect(db_name)
    c = conn.cursor()

    c.execute('''CREATE TABLE IF NOT EXISTS USER_HASH
           (USERNAME   TEXT    PRIMARY KEY NOT NULL,
            HASH       TEXT    NOT NULL,
            USER_ID    TEXT    NOT NULL,
            OTP_SECRET TEXT    NOT NULL);''')
    conn.commit()

    try:
        username = request.form['username']
        password = request.form['password']

        hash_value = hashlib.sha256(password.encode()).hexdigest()
        user_id = str(uuid.uuid4())
        otp_secret = pyotp.random_base32()

        c.execute(
            "INSERT INTO USER_HASH (USERNAME, HASH, USER_ID, OTP_SECRET) VALUES (?, ?, ?, ?)",
            (username, hash_value, user_id, otp_secret)
        )
        conn.commit()

    except sqlite3.IntegrityError:
        conn.close()
        return "username has been registered."

    print('username:', username, 'hash:', hash_value)

    conn.close()
    return "signup success"


def verify_hash(username, password):
    conn = sqlite3.connect(db_name)
    c = conn.cursor()

    c.execute(
        "SELECT HASH FROM USER_HASH WHERE USERNAME = ?",
        (username,)
    )

    records = c.fetchone()
    conn.close()

    if not records:
        return False

    return records[0] == hashlib.sha256(password.encode()).hexdigest()


@app.route('/login/v2', methods=['GET', 'POST'])
def login_v2():
    if request.method == 'POST':
        if verify_hash(request.form['username'], request.form['password']):
            return 'login success'
        return 'Invalid username/password'

    return 'Invalid Method'




def inicializar_usuarios_hash():
    conn = sqlite3.connect(db_name)
    c = conn.cursor()

    c.execute('''CREATE TABLE IF NOT EXISTS USER_HASH
           (USERNAME   TEXT    PRIMARY KEY NOT NULL,
            HASH       TEXT    NOT NULL,
            USER_ID    TEXT    NOT NULL,
            OTP_SECRET TEXT    NOT NULL);''')
    conn.commit()

    for usuario in USUARIOS_GRUPO:
        username = usuario["username"]
        password = usuario["password"]

        hash_value = hashlib.sha256(password.encode()).hexdigest()
        user_id = str(uuid.uuid4())
        otp_secret = pyotp.random_base32()

        try:
            c.execute(
                "INSERT INTO USER_HASH (USERNAME, HASH, USER_ID, OTP_SECRET) VALUES (?, ?, ?, ?)",
                (username, hash_value, user_id, otp_secret)
            )

            print("Usuario creado:", username)
            print("Hash generado:", hash_value)
            print("-" * 60)

        except sqlite3.IntegrityError:
            print("Usuario ya existe:", username)

    conn.commit()
    conn.close()


if __name__ == '__main__':
    inicializar_usuarios_hash()
    app.run(host='0.0.0.0', port=5800, ssl_context='adhoc')
