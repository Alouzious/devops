import os
import pymysql
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    conn = pymysql.connect(
        host=os.environ["DB_HOST"],
        user="root",
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
    )
    cur = conn.cursor()
    cur.execute("SELECT VERSION()")
    version = cur.fetchone()[0]
    conn.close()
    return f"Kabale University system is running. MySQL version: {version}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
