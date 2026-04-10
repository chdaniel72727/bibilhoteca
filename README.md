# bibilhoteca

Este projeto é uma versão simples de uma biblioteca inteligente em Python.

O código foi organizado em módulos para separar responsabilidades:

- `biblioteca.py`: contém a classe `Biblioteca`, responsável por gerenciar a lista de livros e gravar/carregar dados em um arquivo JSON.
- `livro.py`: define a classe `Livro`, que representa o modelo de um livro com título, autor e ano.
- `validadores.py`: contém funções para validar e-mail e matrícula usando expressões regulares.
- `index.py`: script principal que demonstra como criar bibliotecas, adicionar livros, salvar e carregar do arquivo, além de validar dados.

Funcionalidades principais:

- Adição de livros com validação de título e autor.
- Busca de livros por termo no título.
- Persistência em arquivo JSON (`biblioteca.json`).
- Validação de `email` e `matricula` com regex.

## Como usar

Execute o script principal:

```bash
python index.py
```

O programa agora é interativo e permite:

1. adicionar novos livros pelo teclado;
2. listar todos os livros carregados;
3. buscar livros por termo no título;
4. salvar a biblioteca em `biblioteca.json`;
5. carregar livros de `biblioteca.json`.

Ao iniciar, a aplicação também valida um e-mail e uma matrícula com regex.

Também são carregados livros de exemplo automaticamente para você começar a testar.
