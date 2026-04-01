while True: 
  escolha = str(input('confirmar operação? '))
  match escolha: 
   case 'sim' | 'yes' | 's' | 'y':
      print('confrimado!')
      break
   case 'não' | 'no' | 'n' | 'nope':
      print('rejeitado!')
      break 
   case _: 
      print('selecione novamente!: ')