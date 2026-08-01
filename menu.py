import contatos, funcionalidades, arquivo
from time import sleep
lista_contato = 'arquivo.json'
if arquivo.arquivo_existente(lista_contato):
    contatos.contatos = arquivo.ler_arquivo(lista_contato)
else:
    arquivo.criar_arquivo(lista_contato)
while True:
    print('''
{1} Cadastrar Contato
{2} Editar Nome
{3} Editar Número
{4} Excluir Contato
{5} Buscar Contato
{6} Listar Contatos
{0} Sair
''')
    try:
        opc = int(input('Escolha uma opção: '))
        if opc not in [1,2,3,4,5,6,0]:
            print('Opção inválida! Digite uma opção do menu.')
            continue

        if opc == 1:
            contatos.cadastrar_contato(contatos.contatos)
            arquivo.salvar_arquivo(lista_contato, contatos.contatos)
        elif opc == 2:
            contatos.editar_nome(contatos.contatos)
            arquivo.salvar_arquivo(lista_contato, contatos.contatos)
        elif opc == 3:
            contatos.editar_numero(contatos.contatos)
            arquivo.salvar_arquivo(lista_contato, contatos.contatos)
        elif opc == 4:
            contatos.remover_contato(contatos.contatos)
            arquivo.salvar_arquivo(lista_contato, contatos.contatos)
        elif opc == 5:
            if not contatos.contatos:
                print('Nenhum contato cadastrado.')
            else:
                funcionalidades.titulo('BUSCAR CONTATO')
                contato = funcionalidades.pesquisar(contatos.contatos)
                if contato: 
                    for chave, valor in contato.items():
                        print(f'{chave} : {valor}')
                else:    
                    print('Procure outro contato')
        elif opc == 6:
            contatos.listar_contatos(contatos.contatos)
        elif opc == 0:
            print('Fechando lista de contatos...')
            sleep(0.8)
            print('Salvando dados!')
            sleep(1.5)
            break
    except ValueError:
        print('Error: Digite novamente uma opção válida.')

print('Volte sempre!')