import sys
import threading
import webbrowser
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import uvicorn

app = FastAPI()

from db import init_db
init_db()

from fastapi import Body

@app.post("/operacao")
def adicionar_operacao(data: dict = Body(...)):
    from db import get_conn
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO operacoes (ativo, quantidade, preco, tipo, data) VALUES (?, ?, ?, ?, ?)",
        (
            data["ativo"],
            data["quantidade"],
            data["preco"],
            data["tipo"],
            data["data"],
        ),
    )
    conn.commit()
    conn.close()
    return {"status": "ok"}
@app.get("/operacoes")
def listar_operacoes():
    from db import get_conn
    conn = get_conn()
    cur = conn.cursor()
    rows = cur.execute("SELECT ativo, quantidade, preco, tipo, data FROM operacoes").fetchall()
    conn.close()
    return [
        {
            "ativo": r[0],
            "quantidade": r[1],
            "preco": r[2],
            "tipo": r[3],
            "data": r[4],
        }
        for r in rows
    ]

@app.get("/resultado")
def resultado():
    from db import get_conn
    from calc import calcular_resultado

    conn = get_conn()
    rows = conn.cursor().execute(
        "SELECT ativo, quantidade, preco, tipo, data FROM operacoes"
    ).fetchall()
    conn.close()

    ops = [{
        "ativo": r[0],
        "quantidade": r[1],
        "preco": r[2],
        "tipo": r[3],
        "data": r[4],
    } for r in rows]

    return calcular_resultado(ops)

@app.get("/export/csv")
def export_csv():
    from export_csv import exportar_csv
    dados = resultado()
    path = "resultado.csv"
    exportar_csv(dados, path)
    return {"arquivo": path}

@app.get("/export/pdf")
def export_pdf():
    from export_pdf import exportar_pdf
    dados = resultado()
    path = "resultado.pdf"
    exportar_pdf(dados, path)
    return {"arquivo": path}


BASE_DIR = Path(getattr(sys, "_MEIPASS", Path(__file__).parent))

app.mount(
    "/",
    StaticFiles(directory=BASE_DIR / "static", html=True),
    name="static"
)

def open_browser():
    webbrowser.open("http://127.0.0.1:8000")

if __name__ == "__main__":
    threading.Timer(1.5, open_browser).start()
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,
        log_config=None,
        access_log=False
    )
