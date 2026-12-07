import json

pessoa = {
    'nome': 'Luiz Otávio 2',
    'sobrenome': 'Miranda',
    'enderecos': [
        {'rua': 'R1', 'numero': 32},
        {'rua': 'R2', 'numero': 55},
    ],
    'altura': 1.8,
    'numeros_preferidos': (2, 4, 6, 8, 10),
    'dev': True,
    'nada': None,
}

print(type(pessoa.get('numeros_preferidos')))

with open('secao_04/aula117.json', 'w') as arquivo:
    json.dump(
        pessoa, 
        arquivo,
        ensure_ascii=False,
        indent=4
    )

with open('secao_04/aula117.json', 'r') as arquivo:
    pessoa = json.load(arquivo)
    print(pessoa)