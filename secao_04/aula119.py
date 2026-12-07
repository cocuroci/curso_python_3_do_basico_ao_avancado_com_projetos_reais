# Exercício - Lista de tarefas com desfazer e refazer
# Música para codar =)
# Everybody wants to rule the world - Tears for fears
# todo = [] -> lista de tarefas
# todo = ['fazer café'] -> Adicionar fazer café
# todo = ['fazer café', 'caminhar'] -> Adicionar caminhar
# desfazer = ['fazer café',] -> Refazer ['caminhar']
# desfazer = [] -> Refazer ['caminhar', 'fazer café']
# refazer = todo ['fazer café']
# refazer = todo ['fazer café', 'caminhar']

def listar(tarefas):
    print()

    if not tarefas:
        print('Lista de tarefas está vazia')
        return

    for tarefa in tarefas:
        print(f'\t{tarefa}')

    print()

def desfazer(tarefas, tarefas_refazer):
    print()

    if not tarefas:
        print('Nenhuma tarefa para desfazer')
        return

    tarefa = tarefas.pop()
    tarefas_refazer.append(tarefa)
    listar(tarefas)

def refazer(tarefas, tarefas_refazer):
    print()

    if not tarefas_refazer:
        print('Nenhuma tarefa para refazer')
        return

    tarefa = tarefas_refazer.pop()
    tarefas.append(tarefa)
    listar(tarefas)

    
tarefas = []
tarefas_refazer = []

while True:
    print()
    print('Comandos: listar, desfazer e refazer: ')
    tarefa = input('Digite uma tarefa ou comando: ')

    if tarefa.lower() == 'listar':
        listar(tarefas)
        continue
    elif tarefa.lower() == 'desfazer':
        desfazer(tarefas, tarefas_refazer)
        continue
    elif tarefa.lower() == 'refazer':
        refazer(tarefas, tarefas_refazer)
        continue
    else:
        tarefas.append(tarefa)
        continue