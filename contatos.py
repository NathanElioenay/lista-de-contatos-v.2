import funcionalidades
contatos = []
#cadastrar contato
def cadastrar_contato(lista):
    import phonenumbers
    contato = {}
    funcionalidades.titulo('CADASTRAR CONTATO')
    while True:
        nome = input('Digite o nome: ').strip().title()
        if nome.replace(' ', '').isalpha():
            contato['nome'] = nome
            break
        print('Error: deve conter apenas letras.')
    while True:
        tel = input('Digite o telefone: ')
        try:
            telefone = phonenumbers.parse(tel, 'BR')
            if phonenumbers.is_valid_number(telefone):
                contato['telefone'] = phonenumbers.format_number(
                    telefone, phonenumbers.PhoneNumberFormat.E164
                )
                break
            else:
                print('Error: O número não é válido.')
        except phonenumbers.NumberParseException:
            print('Error: Formato do telefone inválido')
    
    lista.append(contato)
    print(f'Contato {contato["nome"]} cadastrado com sucesso!')

#editar contato

def editar_nome(lista):
    if not lista:
        print('Nenhum contato cadastrado.')
        return
   
    funcionalidades.titulo('EDITAR NOME/CONTATO')
    contato = funcionalidades.pesquisar(lista)

    if contato is None:
        return
    print('Alterar nome:')
    
    while True:
        novo_nome = input('Novo nome: ').strip().title()
        if novo_nome.replace(' ','').isalpha():
                contato['nome'] = novo_nome
                print('Nome alterado com sucesso!')
                break
        else:
            print('Error: digite apenas letras.')

#editar numero
def editar_numero(lista):
    import phonenumbers
    if not lista:
        print('Nenhum contato cadastrado.')
        return

    funcionalidades.titulo('EDITAR NUMERO/CONTATO')
    contato = funcionalidades.pesquisar(lista)

    if contato is None:
        return

    print('Alterar número:')

    while True:
        novo_tel = input('Digite o novo número: ')
        try:
            telefone = phonenumbers.parse(novo_tel, 'BR')
            if phonenumbers.is_valid_number(telefone):
                contato['telefone'] = phonenumbers.format_number(
                    telefone, phonenumbers.PhoneNumberFormat.E164
                )
                print(f'Número de {contato["nome"]} alterado com sucesso!')
                break
        except phonenumbers.NumberParseException:
            print('Error: Formato do telefone inválido')

#excluir contato
def remover_contato(lista):
    if not lista:
        print('Nenhum contato cadastrado.')
        return

    funcionalidades.titulo('EXCLUIR CONTATO')
    contato = funcionalidades.pesquisar(lista)

    if contato is None:
        return

    lista.remove(contato)
    print(f'Contato {contato["nome"]} removido com sucesso!')
#listar contatos
def listar_contatos(lista):
    if not lista:
        print('Nenhum contato cadastrado.')
    else:
        funcionalidades.titulo('CONTATOS CADASTRADOS')
        for i in lista:
            for chave, valor in i.items():
                print(f'{chave}: {valor}')
            print('======================')