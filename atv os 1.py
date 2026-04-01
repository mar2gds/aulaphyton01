import subprocess 
import os

def executar_comando(comando): 
    try: 
        resultado = subprocess.run(comando, shell=True)
    except Exception as e:
        print('Erro ao executar comando: ',e)

def mostrar_ip():
    executar_comando('ipconfig')
def renovar_ip():
    executar_comando('ipconfig /renew')
def mostrar_ip_completo():
    executar_comando('ipconfig /all')
def mostrar_arquivos():
    executar_comando('dir')
def mostrar_cd_pastas():
    executar_comando('executar pastas (cd)')
def executar_limpar_tela():
    executar_comando('cls (limpar a tela)')
def processos_em_execução():
    executar_comando('tasklist')
def criar_pastas():
    executar_comando('mkdir')
def desligar_pc():
    executar_comando('shutdown')
def ping_host():
    host = input('digite o ip ou hostname: ')
    executar_comando(f'ping {host}')

def menu():
    while True:
        print('\n-----ferramenta de rede------')
        print('1- mostrar ipconfig')
        print('2- renovar ip /renew')
        print('3- mostrar configurações de rede completa /all')
        print('4- mostrar arquivos /dir')
        print('5- mostrar pastas /cd')
        print('6- limpar telas /cls')
        print('7- processos em execução /tasklist')
        print('8- criar pastas /mkdir')
        print('9- executar desligamento do pc /shutdown')
        print('10- ping')
        print('0 - sair')
        print('---------criado por Maria-----------')

        opcao = str(input('escolha: '))

        match opcao:
            case '1':
                mostrar_ip()
            case '2':
                renovar_ip()
            case '3':
                mostrar_ip_completo()
            case '4':
                mostrar_arquivos()
            case '5':
                mostrar_cd_pastas()
            case '6':
               executar_limpar_tela()
            case '7':
                processos_em_execução()
            case '8':
                criar_pastas()
            case '9':
                desligar_pc()
            case '10':
                ping_host()
            case '0':
                print('saindo')
                break
            case _: 
                print('eita caba sabido!')

if __name__ == '__main__':

    menu() 