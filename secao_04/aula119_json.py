from json import JSONDecodeError
import json

file = 'secao_04/tasks.json'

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

def read_tasks(tasks, file):
    data = tasks
    try:
        with open(file, 'r', encoding='utf8') as archive:
            data = json.load(archive)
    except FileNotFoundError:
        save(data, file)
        print('Arquivo não existe')
    return data

def save(tasks, file):
    with open(file, 'w', encoding='utf8') as archive:
        json.dump(
            tasks, 
            archive,
            ensure_ascii=False,
            indent=2
        )
            

tasks = read_tasks([], file)
tasks_r = []

while True:
    print()
    print('Comandos: listar, desfazer e refazer: ')
    tarefa = input('Digite uma tarefa ou comando: ')

    if tarefa.lower() == 'listar':
        listar(tasks)
        save(tasks, file)
        continue
    elif tarefa.lower() == 'desfazer':
        desfazer(tasks, tasks_r)
        save(tasks, file)
        continue
    elif tarefa.lower() == 'refazer':
        refazer(tasks, tasks_r)
        save(tasks, file)
        continue
    else:
        tasks.append(tarefa)
        save(tasks, file)
        continue