def pesquisar(lista):
        while True:
            nome = input('Digite o nome do contato:').strip().title()
            if not nome.replace(' ', '').isalpha():
                 print('Error: digite apenas letras.')
                 continue
            for contato in lista:
                  if contato['nome'] == nome:
                        return contato
            print('Contato não encontrado ou não cadastrado.')
            return None


def titulo(txt):
     print('='*25)
     print(txt.center(25))
     print('='*25)