class Produto:
    def __init__(self, nome, quantidade):
        self.nome = nome
        self.quantidade = quantidade

    def adicionar(self, qtd):
        self.quantidade += qtd
        print("Quantidade adicionada!")

    def remover(self, qtd):
        if qtd <= self.quantidade:
            self.quantidade -= qtd
            print("Quantidade removida!")
        else:
            print("Estoque insuficiente.")


class Estoque:
    def __init__(self):
        self.produtos = {}

    def cadastrar_produto(self):
        nome = input("Nome do produto: ")
        quantidade = int(input("Quantidade: "))

        if nome in self.produtos:
            print("Produto já existe!")
        else:
            self.produtos[nome] = Produto(nome, quantidade)
            print("Produto cadastrado!")

    def listar_produtos(self):
        if not self.produtos:
            print("Estoque vazio.")
        else:
            for produto in self.produtos.values():
                print(f"{produto.nome} - {produto.quantidade} unidades")

    def adicionar_estoque(self):
        nome = input("Nome do produto: ")
        qtd = int(input("Quantidade para adicionar: "))

        if nome in self.produtos:
            self.produtos[nome].adicionar(qtd)
        else:
            print("Produto não encontrado.")

    def remover_estoque(self):
        nome = input("Nome do produto: ")
        qtd = int(input("Quantidade para remover: "))

        if nome in self.produtos:
            self.produtos[nome].remover(qtd)
        else:
            print("Produto não encontrado.")


estoque = Estoque()

while True:
    print("\n=== SISTEMA DE ESTOQUE ===")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Adicionar estoque")
    print("4 - Remover estoque")
    print("5 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        estoque.cadastrar_produto()

    elif opcao == "2":
        estoque.listar_produtos()

    elif opcao == "3":
        estoque.adicionar_estoque()

    elif opcao == "4":
        estoque.remover_estoque()

    elif opcao == "5":
        print("Saindo do sistema...")
        break

    else:
        print("Opção inválida.")