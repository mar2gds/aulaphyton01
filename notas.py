import json
import os

arquivo = 'notas.json'

def carregar_notas():
    if os.path.exists(arquivo):
        with open(arquivo, 'r') as f:
            return json.load(f)
    return []
def salvar_notas(notas):
    with open(arquivo, 'w') as f:
        json.dump(notas, f, ident=4)
def adicionar_notas():
    titulo = str(input('titulo da nota: '))
    conteudo = str(input('conteudo da nota: '))

    notas = carregar_notas()
    nota = {
      'titulo': titulo,
      'conteudo' :conteudo,

    }

