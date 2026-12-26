import requests
import unicodedata 
import sqlite3
import os


from dotenv import load_dotenv
load_dotenv()
webhook = os.getenv("WEBHOOK_URL")

resposta = requests.get("https://portal.gupy.io/api/job-search/jobs?jobName=java&limit=50")
dados = resposta.json()

cx = sqlite3.connect("vagas.db")
cursor = cx.cursor ()
cursor.execute( """
    CREATE TABLE IF NOT EXISTS vagas (
    id INTEGER PRIMARY KEY
    )
"""          
)
cx.commit()


for vaga in dados["data"]:
        separado = unicodedata.normalize("NFKD", vaga["name"])
        nome = separado.encode("ascii", "ignore").decode("ascii").lower()
        if ("junior" in nome or "estagi" in nome) and "exclusiva pcd" not in nome:
            if vaga["workplaceType"] == "remote" or vaga["city"] == "Fortaleza":
                cursor.execute("SELECT * FROM vagas WHERE id = ?", (vaga["id"],))
                resultado = cursor.fetchone()
                if resultado == None:
                    texto = f"{vaga['name']} - {vaga['jobUrl']} - {vaga['workplaceType']}"
                    envio = requests.post(webhook, json={"content": texto})
                    envio.raise_for_status()
                    cursor.execute("INSERT INTO vagas (id) VALUES (?)", (vaga["id"],))
                    cx.commit()
                    print(len(dados["data"]))
                        
