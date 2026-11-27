# SISTEMA DE GESTAO DE BIBLIOTECA
# Desenvolvido em Python - armazenamento em memoria (listas e dicionarios)

from datetime import date


class Livro:
    def __init__(self, codigo, titulo, autor):
        self.codigo = codigo
        self.titulo = titulo
        self.autor = autor
        self.disponivel = True

    def para_dicionario(self):
        return {
            "codigo": self.codigo,
            "titulo": self.titulo,
            "autor": self.autor,
            "disponivel": self.disponivel
        }


class Usuario:
    def __init__(self, nome, identificacao):
        self.nome = nome
        self.identificacao = identificacao


class Emprestimo:
    def __init__(self, livro, usuario):
        self.livro = livro
        self.usuario = usuario
        self.data_emprestimo = date.today().strftime("%d/%m/%Y")
        self.data_devolucao = None
        self.status = "Ativo"

    def registrar_devolucao(self):
        self.data_devolucao = date.today().strftime("%d/%m/%Y")
        self.status = "Devolvido"


class Biblioteca:
    def __init__(self):
        # Acervo inicial com quatro livros armazenados em dicionarios.
        self.acervo = [
            {"codigo": 1, "titulo": "Dom Casmurro", "autor": "Machado de Assis", "disponivel": True},
            {"codigo": 2, "titulo": "O Pequeno Principe", "autor": "Antoine de Saint-Exupery", "disponivel": True},
            {"codigo": 3, "titulo": "A Hora da Estrela", "autor": "Clarice Lispector", "disponivel": True},
            {"codigo": 4, "titulo": "Capitaes da Areia", "autor": "Jorge Amado", "disponivel": True}
        ]
        self.usuarios = []
        self.emprestimos = []
        self.proximo_codigo = 5

    def cadastrar_livro(self, titulo, autor):
        if not titulo.strip() or not autor.strip():
            print("Titulo e autor nao podem ficar vazios.")
            return

        livro = Livro(self.proximo_codigo, titulo.strip(), autor.strip())
        self.acervo.append(livro.para_dicionario())
        self.proximo_codigo += 1
        print("Livro cadastrado com sucesso!")

    def listar_livros(self):
        if not self.acervo:
            print("O acervo esta vazio.")
            return

        print("\n--- ACERVO DA BIBLIOTECA ---")
        for livro in self.acervo:
            situacao = "Disponivel" if livro["disponivel"] else "Emprestado"
            print(f'Codigo: {livro["codigo"]} | Titulo: {livro["titulo"]} | '
                  f'Autor: {livro["autor"]} | Situacao: {situacao}')

    def buscar_livro(self, codigo):
        for livro in self.acervo:
            if livro["codigo"] == codigo:
                return livro
        return None

    def cadastrar_usuario(self, nome, identificacao):
        if not nome.strip() or not identificacao.strip():
            print("Nome e identificacao sao obrigatorios.")
            return

        for usuario in self.usuarios:
            if usuario.identificacao == identificacao.strip():
                print("Ja existe um usuario com essa identificacao.")
                return

        self.usuarios.append(Usuario(nome.strip(), identificacao.strip()))
        print("Usuario cadastrado com sucesso!")

    def buscar_usuario(self, identificacao):
        for usuario in self.usuarios:
            if usuario.identificacao == identificacao:
                return usuario
        return None

    def realizar_emprestimo(self, codigo, identificacao):
        livro = self.buscar_livro(codigo)
        usuario = self.buscar_usuario(identificacao)

        if livro is None:
            print("Livro nao encontrado.")
            return
        if usuario is None:
            print("Usuario nao encontrado. Cadastre o usuario primeiro.")
            return
        if not livro["disponivel"]:
            print("Este livro ja esta emprestado.")
            return

        livro["disponivel"] = False
        emprestimo = Emprestimo(livro, usuario)
        self.emprestimos.append(emprestimo)
        print(f'Emprestimo realizado para {usuario.nome}!')

    def devolver_livro(self, codigo, identificacao):
        for emprestimo in self.emprestimos:
            if (emprestimo.livro["codigo"] == codigo
                    and emprestimo.usuario.identificacao == identificacao
                    and emprestimo.status == "Ativo"):
                emprestimo.registrar_devolucao()
                emprestimo.livro["disponivel"] = True
                print("Devolucao registrada com sucesso!")
                return

        print("Nao foi encontrado emprestimo ativo com esses dados.")

    def listar_emprestimos(self):
        if not self.emprestimos:
            print("Ainda nao existem emprestimos registrados.")
            return

        print("\n--- HISTORICO DE EMPRESTIMOS ---")
        for item in self.emprestimos:
            print(f'Livro: {item.livro["titulo"]} | Usuario: {item.usuario.nome} | '
                  f'Retirada: {item.data_emprestimo} | '
                  f'Devolucao: {item.data_devolucao or "Pendente"} | Status: {item.status}')


def mostrar_menu():
    print("\n========== BIBLIOTECA ==========")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Cadastrar usuario")
    print("4 - Realizar emprestimo")
    print("5 - Devolver livro")
    print("6 - Consultar emprestimos")
    print("0 - Sair")
    print("================================")


def main():
    biblioteca = Biblioteca()

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "1":
            titulo = input("Titulo do livro: ")
            autor = input("Autor do livro: ")
            biblioteca.cadastrar_livro(titulo, autor)

        elif opcao == "2":
            biblioteca.listar_livros()

        elif opcao == "3":
            nome = input("Nome do usuario: ")
            identificacao = input("Matricula ou identificacao: ")
            biblioteca.cadastrar_usuario(nome, identificacao)

        elif opcao == "4":
            try:
                codigo = int(input("Codigo do livro: "))
                identificacao = input("Identificacao do usuario: ").strip()
                biblioteca.realizar_emprestimo(codigo, identificacao)
            except ValueError:
                print("Digite um codigo numerico valido.")

        elif opcao == "5":
            try:
                codigo = int(input("Codigo do livro: "))
                identificacao = input("Identificacao do usuario: ").strip()
                biblioteca.devolver_livro(codigo, identificacao)
            except ValueError:
                print("Digite um codigo numerico valido.")

        elif opcao == "6":
            biblioteca.listar_emprestimos()

        elif opcao == "0":
            print("Sistema encerrado. Ate logo!")
            break

        else:
            print("Opcao invalida. Tente novamente.")


if __name__ == "__main__":
    main()
