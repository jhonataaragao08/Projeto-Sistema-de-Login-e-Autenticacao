class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = True

    def emprestar(self):
        if self.disponivel:
            self.disponivel = False
            print("Livro emprestado com sucesso!")
        else:
            print("Livro já está emprestado.")

    def devolver(self):
        self.disponivel = True
        print("Livro devolvido com sucesso!")


class Biblioteca:
    def __init__(self):
        self.livros = []

    def cadastrar_livro(self):
        titulo = input("Digite o título do livro: ")
        autor = input("Digite o autor: ")

        livro = Livro(titulo, autor)
        self.livros.append(livro)

        print("Livro cadastrado com sucesso!\n")

    def listar_livros(self):
        if not self.livros:
            print("Nenhum livro cadastrado.\n")
            return

        for i, livro in enumerate(self.livros):
            status = "Disponível" if livro.disponivel else "Emprestado"
            print(f"{i} - {livro.titulo} | {livro.autor} | {status}")
        print()

    def emprestar_livro(self):
        self.listar_livros()
        indice = int(input("Digite o número do livro: "))

        if 0 <= indice < len(self.livros):
            self.livros[indice].emprestar()
        else:
            print("Livro inválido.\n")

    def devolver_livro(self):
        self.listar_livros()
        indice = int(input("Digite o número do livro: "))

        if 0 <= indice < len(self.livros):
            self.livros[indice].devolver()
        else:
            print("Livro inválido.\n")


biblioteca = Biblioteca()

while True:
    print("\n===== SISTEMA DE BIBLIOTECA =====")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Emprestar livro")
    print("4 - Devolver livro")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        biblioteca.cadastrar_livro()

    elif opcao == "2":
        biblioteca.listar_livros()

    elif opcao == "3":
        biblioteca.emprestar_livro()

    elif opcao == "4":
        biblioteca.devolver_livro()

    elif opcao == "5":
        print("Saindo...")
        break

    else:
        print("Opção inválida.")

class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = True

    def emprestar(self):
        if self.disponivel:
            self.disponivel = False
            print("Livro emprestado com sucesso!")
        else:
            print("Livro já está emprestado.")

    def devolver(self):
        self.disponivel = True
        print("Livro devolvido com sucesso!")


class Biblioteca:
    def __init__(self):
        self.livros = []

    def cadastrar_livro(self):
        titulo = input("Digite o título do livro: ")
        autor = input("Digite o autor: ")

        livro = Livro(titulo, autor)
        self.livros.append(livro)

        print("Livro cadastrado com sucesso!\n")

    def listar_livros(self):
        if not self.livros:
            print("Nenhum livro cadastrado.\n")
            return

        for i, livro in enumerate(self.livros):
            status = "Disponível" if livro.disponivel else "Emprestado"
            print(f"{i} - {livro.titulo} | {livro.autor} | {status}")
        print()

    def emprestar_livro(self):
        self.listar_livros()
        indice = int(input("Digite o número do livro: "))

        if 0 <= indice < len(self.livros):
            self.livros[indice].emprestar()
        else:
            print("Livro inválido.\n")

    def devolver_livro(self):
        self.listar_livros()
        indice = int(input("Digite o número do livro: "))

        if 0 <= indice < len(self.livros):
            self.livros[indice].devolver()
        else:
            print("Livro inválido.\n")


biblioteca = Biblioteca()

while True:
    print("\n===== SISTEMA DE BIBLIOTECA =====")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Emprestar livro")
    print("4 - Devolver livro")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        biblioteca.cadastrar_livro()

    elif opcao == "2":
        biblioteca.listar_livros()

    elif opcao == "3":
        biblioteca.emprestar_livro()

    elif opcao == "4":
        biblioteca.devolver_livro()

    elif opcao == "5":
        print("Saindo...")
        break

    else:
        print("Opção inválida.")