import json
from datetime import datetime

LOG_FILE = "data/logs.txt"

def registrar(usuario, acao):
    agora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    linha = f"[{agora}] USUARIO: {usuario} | ACAO: {acao}\n"
    
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(linha)