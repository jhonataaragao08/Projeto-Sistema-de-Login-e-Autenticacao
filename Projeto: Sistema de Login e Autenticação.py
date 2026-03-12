class Usuario:
    def __init__(self, nome, senha):
        self.nome = nome
        self.senha = senha

class SistemaLogin:
    def __init__(self):
        self.usuarios = {}

    def cadastrar(self):
        nome = input("Digite o nome: ")
        senha = input("Digite a senha: ")

        if nome in self.usuarios:
            print("Usuário já existe")
        else:
            self.usuarios[nome] = Usuario(nome, senha)
            print("Usuário cadastrado!")

    def login(self):
        nome = input("Nome: ")
        senha = input("Senha: ")

        if nome in self.usuarios and self.usuarios[nome].senha == senha:
            print("Login realizado!")
        else:
            print("Usuário ou senha incorretos")
class Usuario:
    def __init__(self, nome, senha):
        self.nome = nome
        self.senha = senha

class SistemaLogin:
    def __init__(self):
        self.usuarios = {}

    def cadastrar(self):
        nome = input("Digite o nome: ")
        senha = input("Digite a senha: ")

        if nome in self.usuarios:
            print("Usuário já existe")
        else:
            self.usuarios[nome] = Usuario(nome, senha)
            print("Usuário cadastrado!")

    def login(self):
        nome = input("Nome: ")
        senha = input("Senha: ")

        if nome in self.usuarios and self.usuarios[nome].senha == senha:
            print("Login realizado!")
        else:
            print("Usuário ou senha incorretos")