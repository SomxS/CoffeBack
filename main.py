from fastapi import FastAPI
from database import get_connection

app = FastAPI()

@app.get("/")
def init():

    try:
        conn = get_connection()
        with conn.cursor() as cursor:
            cursor.execute("SELECT * from area")  # Test de conexión

        conn.close()
        return {"message": "✅ Conexión a la base de datos exitosa"}
    except Exception as e:
        return {"message": "❌ Error", "type": type(e).__name__, "error": str(e)}
