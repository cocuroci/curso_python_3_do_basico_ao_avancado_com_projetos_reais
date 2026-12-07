# Criando arquivos com Python + Context Manager with
# Usamos a função open para abrir
# um arquivo em Python (ele pode ou não existir)
# Modos:
# r (leitura), w (escrita), x (para criação)
# a (escreve ao final), b (binário)
# t (modo texto), + (leitura e escrita)
# Context manager - with (abre e fecha)
# Métodos úteis
# write, read (escrever e ler)
# writelines (escrever várias linhas)
# seek (move o cursor)
# readline (ler linha)
# readlines (ler linhas)
# Vamos falar mais sobre o módulo os, mas:
# os.remove ou unlink - apaga o arquivo
# os.rename - troca o nome ou move o arquivo
# Vamos falar mais sobre o módulo json, mas:
# json.dump = Gera um arquivo json
# json.load

import os

caminho = 'aula116.txt'

# sem with, precisa fechar sempre
# arquivo = open(caminho, 'w')
# arquivo.close()

# w apaga tudo e rescreve
with open(caminho, 'w+', encoding='uft8') as arquivo:
    arquivo.write('Escrevendo no arquivo\n')
    arquivo.write('Linha 2\n')
    arquivo.writelines(
        [
            "Mais de uma linha\n",
            "Vamos escrever"
        ]
    )
    arquivo.seek(0, 0)
    print(arquivo.read())
    print('Lendo as linhas')
    arquivo.seek(0, 0)
    print(arquivo.readline(), end='')
    print(arquivo.readline().strip())
    print(arquivo.readline().strip())
    arquivo.seek(0, 0)
    print('READLINES')
    for linha in arquivo.readlines():
        print(linha.strip())

print()
print('#' * 10)
print()

with open(caminho, 'r') as arquivo:
    print(arquivo.read())

# os.remove(arquivo)
# os.unlink(arquivo)
# os.rename(arquivo, 'novo')