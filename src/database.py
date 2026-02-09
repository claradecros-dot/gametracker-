import mysql.connector
from contextlib import contextmanager
from config import Config

def get_connection():
    return mysql.connector.connect(
        host=Config.DB_HOST,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        database=Config.DB_NAME
    )

def get_connection_with_retry(retries=5, delay=2):
    import time
    for i in range(retries):
        try:
            return get_connection()
        except mysql.connector.Error:
            time.sleep(delay)
    raise Exception("Impossible de se connecter à la base après plusieurs essais")

@contextmanager
def database_connection():
    conn = get_connection_with_retry()
    try:
        yield conn
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()
