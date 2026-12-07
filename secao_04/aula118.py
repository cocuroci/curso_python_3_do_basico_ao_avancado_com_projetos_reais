# Problema dos parâmetros mutáveis em funções Python

def adiciona_clientes_problema(nome, list=[]):
    list.append(nome)
    return list

def adiciona_clientes(nome, list=None):
    if list is None:
        list = []
    list.append(nome)
    return list

cliente1 = adiciona_clientes_problema('André')
adiciona_clientes_problema('José')
print(cliente1)

cliente2 = adiciona_clientes_problema('Helena')
adiciona_clientes_problema('Maria')
print(cliente2)

print()

cliente3 = adiciona_clientes('Marci')
adiciona_clientes('Ane', cliente3)
print(cliente3)

cliente4 = adiciona_clientes('Aline')
adiciona_clientes('Pode jogar', cliente4)
print(cliente4)