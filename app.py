import sqlite3


def find_user(conn: sqlite3.Connection, name: str):
    # Deliberately unsafe: user input is concatenated into SQL
    query = "SELECT * FROM users WHERE name = '" + name + "'"
    return conn.execute(query).fetchall()


def ping(host: str):
    import os
    os.system("ping -c 1 " + host)
