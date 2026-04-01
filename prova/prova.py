opcao = input ('Você deseja continuar com o programa?'  '\nDigite: \nSim ou Não: ')

match opcao: 
    case 1: 
     print ('Sim \nvocê aceitou continuar com o programa! ')
    case 2: 
     print ('Não \nvocê não aceitou continuar com o programa! :(')
    case _:
     print ('Fechamos o programa por falta de resposta! Até a próxima! :)')

     