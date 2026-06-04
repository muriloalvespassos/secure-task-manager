import json
import hashlib
import os

USERS_FILE = "data/users.json"

def carregar_usuarios():
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, "r", encoding="utf-8") as f:
        conteudo = f.read().strip()
        if not conteudo:
            return {}
        return json.loads(conteudo)

def salvar_usuarios(usuarios):
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(usuarios, f, indent=4, ensure_ascii=False)

def hash_senha(senha):
    return hashlib.sha256(senha.encode()).hexdigest()

def cadastrar_usuario(nome, senha, perfil="usuario"):
    usuarios = carregar_usuarios()
    if nome in usuarios:
        return False, "Usuário já existe."
    usuarios[nome] = {
        "senha": hash_senha(senha),
        "perfil": perfil
    }
    salvar_usuarios(usuarios)
    return True, "Usuário cadastrado com sucesso."

def login(nome, senha):
    usuarios = carregar_usuarios()
    if nome not in usuarios:
        return False, None, "Usuário não encontrado."
    if usuarios[nome]["senha"] != hash_senha(senha):
        return False, None, "Senha incorreta."
    perfil = usuarios[nome]["perfil"]
    return True, perfil, f"Login realizado. Perfil: {perfil}"