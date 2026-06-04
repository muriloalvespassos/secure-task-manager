from auth import cadastrar_usuario, login
from tasks import criar_tarefa, listar_tarefas, concluir_tarefa, deletar_tarefa, listar_usuarios_com_tarefas, verificar_titulo
from logger import registrar

def menu_login():
    print("\n=== SECURE TASK MANAGER ===")
    print("1. Login")
    print("2. Cadastrar usuário")
    print("0. Sair")
    return input("\nEscolha: ")

def menu_principal(perfil):
    print(f"\n=== MENU PRINCIPAL [{perfil.upper()}] ===")
    print("1. Criar tarefa")
    print("2. Listar minhas tarefas")
    print("3. Concluir tarefa")
    if perfil == "admin":
        print("4. Ver tarefas de um usuário")
        print("5. Deletar tarefa de um usuário")
    print("0. Sair")
    return input("\nEscolha: ")

def exibir_tarefas(tarefas):
    if not tarefas:
        print("Nenhuma tarefa encontrada.")
        return
    print("\n=== TAREFAS ===")
    for t in tarefas:
        print(f"[{t['id']}] {t['titulo']} | {t['status']} | {t['criado_em']}")

def selecionar_usuario():
    usuarios = listar_usuarios_com_tarefas()
    if not usuarios:
        print("Nenhum usuário com tarefas encontrado.")
        return None
    print("\n=== USUÁRIOS ===")
    for i, u in enumerate(usuarios, 1):
        print(f"{i}. {u}")
    escolha = input("\nEscolha o número do usuário: ")
    try:
        return usuarios[int(escolha) - 1]
    except:
        print("Opção inválida.")
        return None

def main():
    usuario_logado = None
    perfil_logado = None

    while True:
        if not usuario_logado:
            opcao = menu_login()

            if opcao == "1":
                nome = input("Usuário: ")
                senha = input("Senha: ")
                sucesso, perfil, mensagem = login(nome, senha)
                print(mensagem)
                if sucesso:
                    usuario_logado = nome
                    perfil_logado = perfil
                    registrar(nome, "login no sistema")

            elif opcao == "2":
                nome = input("Novo usuário: ")
                senha = input("Senha: ")
                print("Perfil:")
                print("1. Admin")
                print("2. Usuário")
                opcao_perfil = input("Escolha: ")
                if opcao_perfil == "1":
                    perfil = "admin"
                else:
                    perfil = "usuario"
                sucesso, mensagem = cadastrar_usuario(nome, senha, perfil)
                print(mensagem)
                if sucesso:
                    registrar(nome, "cadastro no sistema")

            elif opcao == "0":
                print("Encerrando...")
                break

        else:
            opcao = menu_principal(perfil_logado)

            if opcao == "1":
                titulo = input("Título da tarefa (0 para cancelar): ")
                if titulo == "0":
                    print("Criação cancelada.")
                else:
                    sucesso, mensagem = verificar_titulo(titulo, usuario_logado)
                    if not sucesso:
                        print(mensagem)
                    else:
                        descricao = input("Descrição (0 para cancelar): ")
                        if descricao == "0":
                            print("Criação cancelada.")
                        else:
                            sucesso, mensagem = criar_tarefa(titulo, descricao, usuario_logado)
                            print(mensagem)
                            if sucesso:
                                registrar(usuario_logado, f"criou tarefa '{titulo}'")

            elif opcao == "2":
                tarefas = listar_tarefas(usuario_logado)
                exibir_tarefas(tarefas)

            elif opcao == "3":
                tarefas = listar_tarefas(usuario_logado)
                exibir_tarefas(tarefas)
                if tarefas:
                    busca = input("\nDigite o ID ou título da tarefa: ")
                    sucesso, mensagem = concluir_tarefa(usuario_logado, busca, perfil_logado, usuario_logado)
                    print(mensagem)
                    if sucesso:
                        registrar(usuario_logado, f"concluiu tarefa '{busca}'")

            elif opcao == "4" and perfil_logado == "admin":
                usuario_alvo = selecionar_usuario()
                if usuario_alvo:
                    tarefas = listar_tarefas(usuario_alvo)
                    exibir_tarefas(tarefas)
                    registrar(usuario_logado, f"visualizou tarefas de '{usuario_alvo}'")

            elif opcao == "5" and perfil_logado == "admin":
                usuario_alvo = selecionar_usuario()
                if usuario_alvo:
                    tarefas = listar_tarefas(usuario_alvo)
                    exibir_tarefas(tarefas)
                    if tarefas:
                        busca = input("\nDigite o ID ou título da tarefa a deletar: ")
                        sucesso, mensagem = deletar_tarefa(usuario_alvo, busca, perfil_logado)
                        print(mensagem)
                        if sucesso:
                            registrar(usuario_logado, f"deletou tarefa '{busca}' do usuário '{usuario_alvo}'")

            elif opcao == "0":
                registrar(usuario_logado, "logout do sistema")
                print(f"Até logo, {usuario_logado}!")
                usuario_logado = None
                perfil_logado = None

if __name__ == "__main__":
    main()