import os, json

def arquivo_existente(lista):
    return os.path.exists(lista)

def criar_arquivo(lista):
    with open(lista, 'w') as arquivo:
        json.dump([], arquivo, indent=4)

def ler_arquivo(lista):
    with open(lista, 'r') as arquivo:
        contatos = json.load(arquivo)
    return contatos

def salvar_arquivo(lista, contatos):
    with open(lista, 'w') as arquivo:
        json.dump(contatos, arquivo, indent=4)