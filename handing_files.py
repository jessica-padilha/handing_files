import time

#### 1. DEFINIÇÃO DAS FUNÇÕES:

# A.função para dar efeito de maquina de escrever:
def efeito_digi(parametro):
    for char in parametro:
        print(char, end='', flush=True)
        time.sleep(0.03)
    print()  

# B.função para ler o arquivo:
def read_file():
    with open ("vocabulary.txt", "r") as f:
        efeito_digi(f.read())

# C.função para adicionar informações ao arquivo:
def write_on_file():
    efeito_digi('Insira o que gostaria de add ao arquivo ou digite "sair" para encerrar.\n')
    with open("vocabulary.txt", "a") as f:
        while True:
            alteracao= input('Palavra: ')
            if alteracao.lower() == 'sair':
                efeito_digi("saindo...")
                break
            elif f.write(alteracao + "\n"):
                efeito_digi("Palavra adicionada com sucesso!")        

# D. função para apagar todos os dados do arquivo:
def clear_file():
    with open("vocabulary.txt", "w") as f:
        pass      
  
#### 2. INTERAÇÃO COM O USUÁRIO:
while True:
    print('O que deseja fazer? \n Escolha uma opção:\n')
    print('1 - Ler o arquivo')
    print('2 - Adicionar verbete ao arquivo')
    print('3 - Limpar o arquivo')
    print('* - Encerrar')
    
    opcao=input()

    if opcao == '1':
        efeito_digi('Aqui está o teor do arquivo:\n')
        read_file()
    elif opcao == '2':
        write_on_file()
    elif opcao == '3':
        clear_file()
        efeito_digi('O arquivo está vazio!')
    elif opcao == '*':
         efeito_digi('encerrando...')
         break
    else:
        print('Opção inválida, tente novamente!\n')