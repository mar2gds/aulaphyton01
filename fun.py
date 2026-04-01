def mostrar_menu():
    print('\n == menu restaurante == ')
    print('1 - ver o cardápio')
    print('2 - fazer o pedido')
    print('3 - ver conta')
    print('4 - sair')
    print('============')

    while True:
        mostrar_menu()
        opção = int(input('escolha uma opção: '))
        match opção:
           case 1: 
                print('---cardápio---: ')
                print('pizza - $35')
                print('hamburguer - $20')
                print('refrigerante - $10')
           case 2:
                print('\no que deseja pedir? ')
                