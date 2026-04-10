import json
import os
from typing import List

from livro import Livro


class Biblioteca:
    """Gerencia uma coleção de livros e persiste em arquivo JSON."""

    def __init__(self, nome: str, arquivo: str = "biblioteca.json"):
        self.nome = nome
        self.arquivo = arquivo
        self.livros: List[Livro] = []

    def adicionar_livro(self, livro: Livro) -> bool:
        if not isinstance(livro, Livro):
            raise TypeError("O objeto deve ser uma instância de Livro.")

        titulo = livro.titulo.strip()
        autor = livro.autor.strip()

        if not titulo:
            print("Erro: título do livro não pode ser vazio.")
            return False

        if not autor:
            print("Erro: autor do livro não pode ser vazio.")
            return False

        if any(item.titulo.lower() == titulo.lower() for item in self.livros):
            print(f"Já existe um livro com o título '{titulo}'.")
            return False

        self.livros.append(Livro(titulo=titulo, autor=autor, ano=livro.ano))
        print(f"Livro '{titulo}' adicionado com sucesso.")
        return True

    def buscar_por_titulo(self, termo: str) -> List[Livro]:
        termo = str(termo).strip()
        if not termo:
            return []
        return [livro for livro in self.livros if termo.lower() in livro.titulo.lower()]

    def salvar_em_arquivo(self) -> None:
        with open(self.arquivo, "w", encoding="utf-8") as arquivo_json:
            json.dump([livro.to_dict() for livro in self.livros], arquivo_json, ensure_ascii=False, indent=2)
        print(f"Biblioteca '{self.nome}' salva em '{self.arquivo}'.")

    def carregar_de_arquivo(self) -> bool:
        if not os.path.exists(self.arquivo):
            print(f"Arquivo '{self.arquivo}' não encontrado.")
            return False

        with open(self.arquivo, "r", encoding="utf-8") as arquivo_json:
            dados = json.load(arquivo_json)
        self.livros = [Livro(**item) for item in dados]
        print(f"Biblioteca '{self.nome}' carregada de '{self.arquivo}'.")
        return True
