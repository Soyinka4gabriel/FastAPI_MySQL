from fastapi import FastAPI, HTTPException
from app.db import get_db_connection
from mysql.connector import Error

app = FastAPI()


@app.get("/users")
def get_users():
    try:
        conn= get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users")
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows
    except Error as e:
        raise HTTPException(status_code=500, detail=str(e))
    