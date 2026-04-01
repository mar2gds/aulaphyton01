julia = {'arroz' , 'café' , 'chocolate' , 'batata frita' , 'leite' , 'nescau'}
carol = {'feijão' , 'batata palha' , 'café' , 'cenoura' , 'maça' , 'banana'} 
brenda = {'ameixa' , 'maxixe' , 'batata inglesa' , 'cacau' , 'farinha' , 'café'} 
maria = {'toddy' , 'café' , 'chocolate' , 'caviar' , 'camarão' , 'lagosta'} 

compras_maria = set(maria)
compras_carol = set(carol)
compras_brenda = set(brenda)
compras_julia = set(julia)

print(f'compras1: {compras_maria}')
print(f'compras2: {compras_carol}')
print(f'compras3: {compras_brenda}')
print(f'compras4: {compras_maria}')

comum = maria.intersection(maria | carol | brenda | julia)
todascomprastotal = maria.union(maria | carol | brenda | julia)

print(f'total das compras: {todascomprastotal}\n')
print(len(todascomprastotal))


