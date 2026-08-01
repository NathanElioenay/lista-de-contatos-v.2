#  Lista de Contatos

Um sistema de gerenciamento de contatos desenvolvido em **Python** como projeto de estudos, com foco na prática de **módulos**, **manipulação de arquivos JSON**, **funções**, **tratamento de exceções** e **organização de código**.

##  Funcionalidades

*  Cadastrar contatos
*  Editar nome
*  Editar número de telefone
*  Buscar contato pelo nome
*  Excluir contato
*  Listar todos os contatos
*  Salvamento automático dos dados em arquivo JSON

##  Tecnologias utilizadas

* Python 3
* JSON (persistência de dados)
* Biblioteca `phonenumbers`

##  Estrutura do projeto

```text
lista-de-contatos/
│
├── menu.py                # Menu principal da aplicação
├── contatos.py            # Operações de cadastro, edição, remoção e listagem
├── funcionalidades.py     # Funções auxiliares
├── arquivo.py             # Manipulação do arquivo JSON
├── arquivo.json           # Banco de dados dos contatos
└── README.md
```

##  Como executar

1. Clone este repositório:

```bash
git clone https://github.com/NathanElioenay/lista-de-contatos-v.2.git
```

2. Acesse a pasta do projeto:

```bash
cd lista-de-contatos-v.2
```

3. Instale a dependência:

```bash
pip install phonenumbers
```

4. Execute o programa:

```bash
python menu.py
```

## Objetivos de aprendizagem

Este projeto foi desenvolvido para praticar conceitos como:

* Organização de projetos em múltiplos módulos;
* Reutilização de funções;
* Manipulação de listas e dicionários;
* Leitura e escrita de arquivos JSON;
* Tratamento de exceções;
* Validação de dados de entrada;
* Utilização de bibliotecas externas (`phonenumbers`).

## Melhorias futuras

* Pesquisa por telefone;
* Evitar nomes duplicados;
* Cadastro de e-mail;
* Cadastro de endereço;
* Marcação de contatos favoritos;
* Ordenação alfabética dos contatos;
* Interface gráfica;
* Testes automatizados.

##  Autor

Projeto desenvolvido por **NathanElioenay** como prática de programação em Python.
