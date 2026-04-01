workshop1 = {'ana' , 'bruna' , 'cleusa' , 'dafne' , 'elena' , 'ana'}
workshop2 = {'alice' , 'brenda' , 'caio' , 'douglas' , 'heitor' , 'caio'}

participantes_a = set(workshop1)
participantes_b = set(workshop2)

print(f'participantes do evento 1: {participantes_a}')
print(f'participantes do evento 2: {participantes_b}')

todos_participantes = participantes_a.union(participantes_b)

print(f'total dos participantes: {todos_participantes}\n')
print(len(todos_participantes))

ambos_workshops = participantes_a.intersection(participantes_b)
print(f'participantes nos dois workshops: {ambos_workshops} \n')

so_a = participantes_a.difference(participantes_b)
print(f'apenas participantes do workshop1: {so_a} ')





