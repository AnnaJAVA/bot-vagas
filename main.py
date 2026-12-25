import requests
import unicodedata 
import sqlite3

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
                    cursor.execute("INSERT INTO vagas (id) VALUES (?)", (vaga["id"],))
                    cx.commit()
                    if vaga["workplaceType"] == "remote": 
                        print(f"{vaga['name']} - {vaga['workplaceType']}" )
                    else: 
                        print(f"{vaga['name']} - {vaga['workplaceType']} - {vaga['city']}")
