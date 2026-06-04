import json
import os
from datetime import datetime

TASKS_FILE = "data/tasks.json"

def carregar_tarefas():
    if not os.path.exists(TASKS_FILE):
        return {}
    with open(TASKS_FILE, "r", encoding="utf-8") as f:
        conteudo = f.read().strip()
        if not conteudo:
            return {}
        return json.loads(conteudo)

def salvar_tarefas(tarefas):
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, indent=4, ensure_ascii=False)

def verificar_titulo(titulo, usuario):
    tarefas = carregar_tarefas()
    if usuario not in tarefas:
        return True, ""
    for t in tarefas[usuario]:
        if t["titulo"].lower() == titulo.lower():
            return False, f"Você já tem uma tarefa com o título '{titulo}'."
    return True, ""

def criar_tarefa(titulo, descricao, criado_por):
    tarefas = carregar_tarefas()
    if criado_por not in tarefas:
        tarefas[criado_por] = []
    id_novo = len(tarefas[criado_por]) + 1
    nova = {
        "id": id_novo,
        "titulo": titulo,
        "descricao": descricao,
        "status": "pendente",
        "criado_por": criado_por,
        "criado_em": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    }
    tarefas[criado_por].append(nova)
    salvar_tarefas(tarefas)
    return True, f"Tarefa '{titulo}' criada com sucesso."

def listar_tarefas(usuario):
    tarefas = carregar_tarefas()
    if usuario not in tarefas or not tarefas[usuario]:
        return []
    return tarefas[usuario]

def listar_usuarios_com_tarefas():
    tarefas = carregar_tarefas()
    return [u for u in tarefas if tarefas[u]]

def buscar_tarefa(usuario, busca):
    tarefas = listar_tarefas(usuario)
    for t in tarefas:
        if str(t["id"]) == str(busca) or t["titulo"].lower() == busca.lower():
            return t
    return None

def concluir_tarefa(usuario, busca, perfil, usuario_logado):
    tarefas = carregar_tarefas()
    if usuario not in tarefas:
        return False, "Usuário não encontrado."
    for tarefa in tarefas[usuario]:
        if str(tarefa["id"]) == str(busca) or tarefa["titulo"].lower() == busca.lower():
            if perfil != "admin" and tarefa["criado_por"] != usuario_logado:
                return False, "Você não tem permissão para alterar essa tarefa."
            tarefa["status"] = "concluída"
            salvar_tarefas(tarefas)
            return True, f"Tarefa '{tarefa['titulo']}' marcada como concluída."
    return False, "Tarefa não encontrada."

def deletar_tarefa(usuario, busca, perfil):
    if perfil != "admin":
        return False, "Apenas administradores podem deletar tarefas."
    tarefas = carregar_tarefas()
    if usuario not in tarefas:
        return False, "Usuário não encontrado."
    original = tarefas[usuario]
    tarefas[usuario] = [t for t in original if str(t["id"]) != str(busca) and t["titulo"].lower() != busca.lower()]
    if len(tarefas[usuario]) == len(original):
        return False, "Tarefa não encontrada."
    salvar_tarefas(tarefas)
    return True, "Tarefa deletada com sucesso."