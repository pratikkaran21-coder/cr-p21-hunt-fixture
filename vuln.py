import sqlite3
import subprocess

def get_user(db_path, name):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    query = "SELECT * FROM users WHERE name = '" + name + "'"
    cur.execute(query)
    return cur.fetchall()

def ping(host):
    cmd = "ping -c 1 " + host
    return subprocess.check_output(cmd, shell=True)

def run(cmd):
    return subprocess.call(cmd, shell=True)
