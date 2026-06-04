# 🔐 Secure Task Manager

Sistema de gerenciamento de tarefas com autenticação, controle de acesso e log de auditoria, desenvolvido em Python puro via terminal.

Projeto desenvolvido com foco em aplicar conceitos reais de segurança da informação em um ambiente corporativo simulado.

---

## 💡 Motivação

Durante meus estudos na Cisco Networking Academy e na formação técnica em Redes de Computadores, aprendi sobre os princípios fundamentais de segurança da informação. Esse projeto nasceu da vontade de aplicar esses conceitos na prática — autenticação segura, controle de acesso e rastreabilidade de ações são pilares de qualquer ambiente corporativo real.

---

## ⚙️ Funcionalidades

- Cadastro de usuários com senha protegida por hash SHA-256
- Login com autenticação segura
- Dois níveis de acesso: **Admin** e **Usuário comum**
- Criação, listagem e conclusão de tarefas
- Busca de tarefas por ID ou título
- Validação de títulos duplicados
- Admin pode visualizar e gerenciar tarefas de qualquer usuário
- Log de auditoria automático de todas as ações do sistema

---

## 🔒 Conceitos de Segurança Aplicados

| Conceito | Implementação |
|---|---|
| Hash de senha | SHA-256 via `hashlib` — senhas nunca salvas em texto puro |
| Controle de acesso (RBAC) | Perfis Admin e Usuário com permissões distintas |
| Princípio do menor privilégio | Usuário comum acessa apenas os próprios dados |
| Log de auditoria | Registro de todas as ações com usuário, ação e timestamp |
| Separação de responsabilidades | Cada módulo cuida de uma responsabilidade específica |

---

## 🗂️ Estrutura do Projeto

secure-task-manager/ ├── data/ │ ├── users.json # Usuários cadastrados │ ├── tasks.json # Tarefas por usuário │ └── logs.txt # Log de auditoria ├── auth.py # Autenticação e cadastro de usuários ├── tasks.py # Gerenciamento de tarefas ├── logger.py # Registro de auditoria └── main.py # Interface principal do sistema

---

## 🚀 Como Rodar

**Pré-requisitos:** Python 3.x instalado

**1. Clone o repositório:**
```bash
git clone https://github.com/muriloalvespassos/secure-task-manager.git
cd secure-task-manager
```

**2. Prepare os arquivos de dados:**

Crie a pasta `data` e os arquivos iniciais:
```bash
mkdir data
echo "{}" > data/users.json
echo "{}" > data/tasks.json
```

**3. Rode o sistema:**
```bash
python main.py
```

---

## 📋 Como Usar

Ao iniciar, você verá o menu principal:

=== GERENCIADOR DE TAREFAS SEGURO ===

1. Conecte-se
2. Cadastrar usuário
0. Sair

Crie um usuário admin primeiro, depois faça login para acessar o sistema completo.

---

## 🛠️ Tecnologias

- Python 3.x
- Bibliotecas nativas: `json`, `hashlib`, `os`, `datetime`
- Sem dependências externas

---

## 👨‍💻 Autor

**Murilo Alves Passos**  
Estudante de Ciência da Computação — UNICID  
Técnico em Redes de Computadores — ETEC  
[GitHub](https://github.com/muriloalvespassos)