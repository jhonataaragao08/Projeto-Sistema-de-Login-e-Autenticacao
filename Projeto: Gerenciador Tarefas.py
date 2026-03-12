class Usuario:
    def __init__(self, nome, senha):
        self.nome = nome
        self.senha = senha
        self.tarefas = []


class Sistema:
    def __init__(self):
        self.usuarios = {}

    def cadastrar_usuario(self):
        nome = input("Nome de usuário: ")
        senha = input("Senha: ")

        if nome in self.usuarios:
            print("Usuário já existe.")
        else:
            self.usuarios[nome] = Usuario(nome, senha)
            print("Usuário cadastrado!")

    def login(self):
        nome = input("Usuário: ")
        senha = input("Senha: ")

        if nome in self.usuarios and self.usuarios[nome].senha == senha:
            print("Login realizado!")
            return self.usuarios[nome]
        else:
            print("Usuário ou senha incorretos.")
            return None


class GerenciadorTarefas:
    def adicionar_tarefa(self, usuario):
        tarefa = input("Digite a tarefa: ")
        usuario.tarefas.append({"tarefa": tarefa, "concluida": False})
        print("Tarefa adicionada!")

    def listar_tarefas(self, usuario):
        if not usuario.tarefas:
            print("Nenhuma tarefa.")
        else:
            for i, tarefa in enumerate(usuario.tarefas):
                status = "✔" if tarefa["concluida"] else "✘"
                print(f"{i} - {tarefa['tarefa']} [{status}]")

    def concluir_tarefa(self, usuario):
        self.listar_tarefas(usuario)
        indice = int(input("Número da tarefa para concluir: "))

        if 0 <= indice < len(usuario.tarefas):
            usuario.tarefas[indice]["concluida"] = True
            print("Tarefa concluída!")
        else:
            print("Tarefa inválida.")


sistema = Sistema()
tarefas = GerenciadorTarefas()

usuario_logado = None

while True:
    if usuario_logado is None:
        print("\n=== SISTEMA ===")
        print("1 - Cadastrar usuário")
        print("2 - Login")
        print("3 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            sistema.cadastrar_usuario()

        elif opcao == "2":
            usuario_logado = sistema.login()

        elif opcao == "3":
            break

    else:
        print(f"\n=== TAREFAS DE {usuario_logado.nome} ===")
        print("1 - Adicionar tarefa")
        print("2 - Listar tarefas")
        print("3 - Concluir tarefa")
        print("4 - Logout")

        opcao = input("Escolha: ")

        if opcao == "1":
            tarefas.adicionar_tarefa(usuario_logado)

        elif opcao == "2":
            tarefas.listar_tarefas(usuario_logado)

        elif opcao == "3":
            tarefas.concluir_tarefa(usuario_logado)

        elif opcao == "4":
            usuario_logado = None