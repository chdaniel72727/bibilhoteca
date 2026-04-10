import os

from biblioteca import Biblioteca
from livro import Livro
from validadores import validar_email, validar_matricula


def criar_livro_interativo() -> Livro | None:
    titulo = input("Digite o título do livro: ").strip()
    if not titulo:
        print("Título não pode ser vazio.")
        return None

    autor = input("Digite o autor do livro: ").strip()
    if not autor:
        print("Autor não pode ser vazio.")
        return None

    ano_texto = input("Digite o ano do livro (opcional): ").strip()
    ano = int(ano_texto) if ano_texto.isdigit() else None

    return Livro(titulo=titulo, autor=autor, ano=ano)


def carregar_livros_exemplo(biblioteca: Biblioteca) -> None:
    livros_exemplo = [
        Livro(titulo="A Arte de Programar", autor="Donald Knuth", ano=1968),
        Livro(titulo="Python Para Todos", autor="Charles Severance", ano=2016),
        Livro(titulo="Clean Code", autor="Robert C. Martin", ano=2008),
        Livro(titulo="Estruturas de Dados em Python", autor="Brad Miller", ano=2012),
        Livro(titulo="Introdução ao Machine Learning", autor="Andriy Burkov", ano=2019),
    ]

    for livro in livros_exemplo:
        biblioteca.adicionar_livro(livro)


def exibir_menu() -> None:
    print("\n--- Menu da Bibilhoteca ---")
    print("1 - Adicionar livro")
    print("2 - Listar livros")
    print("3 - Buscar por título")
    print("4 - Salvar em arquivo")
    print("5 - Carregar de arquivo")
    print("6 - Sair")


def main() -> None:
    biblioteca = Biblioteca("Bibilhoteca Interativa")

    print("Bem-vindo à Bibilhoteca interativa!")

    email_usuario = input("Digite seu e-mail: ").strip()
    matricula_aluno = input("Digite sua matrícula (formato XX999999): ").strip()

    print("Validando dados de contato e matrícula...")
    print(f"Email válido? {validar_email(email_usuario)}")
    print(f"Matrícula válida? {validar_matricula(matricula_aluno)}")

    carregar_livros_exemplo(biblioteca)

    if os.path.exists(biblioteca.arquivo):
        carregar = input(f"Arquivo '{biblioteca.arquivo}' existe. Deseja carregar os livros salvos? (s/n): ").strip().lower()
        if carregar == "s":
            biblioteca.carregar_de_arquivo()

    while True:
        exibir_menu()
        escolha = input("Escolha uma opção: ").strip()

        if escolha == "1":
            livro = criar_livro_interativo()
            if livro:
                biblioteca.adicionar_livro(livro)
        elif escolha == "2":
            print("\nLivros na biblioteca:")
            for livro in biblioteca.livros:
                print(f"- {livro.titulo} ({livro.ano}) - {livro.autor}")
        elif escolha == "3":
            termo = input("Digite o termo de busca: ").strip()
            resultados = biblioteca.buscar_por_titulo(termo)
            print(f"\nLivros encontrados ({len(resultados)}):")
            for livro in resultados:
                print(f"- {livro.titulo} ({livro.ano}) - {livro.autor}")
        elif escolha == "4":
            biblioteca.salvar_em_arquivo()
        elif escolha == "5":
            biblioteca.carregar_de_arquivo()
        elif escolha == "6":
            print("Saindo da Bibilhoteca. Até a próxima!")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
