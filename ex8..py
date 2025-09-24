"""Um professor armazena em um arquivo de texto uma listagem das notas dos alunos na disciplina,
onde cada linha contém o nome do aluno e os valores de quatro notas.
Escreva um programa que leia esse arquivo e calcule a média de cada aluno.
Exemplo do arquivo de entrada:
Maria da Silva Oliveira 4.3 2.5 6.6 10.0
João Santos Pereira 7.0 4.0 2.3 4.4
Ana Carolina Ferreira Lima 10.0 10.0 10.0 9.9
Pedro Oliveira Mendes 4.4 5.5 6.6 7.7"""

with open('notas.txt', 'r', encoding='utf-8') as arquivo:
    for linha in arquivo:

        lista = linha.split(' ')                    # separa as informações da linha

        # calcula a media
        media = (float(lista[-1]) + float(lista[-2]) + float(lista[-3]) + float(lista[-4])) / 4

        lista_nomes = lista[:-4]                    # gera uma lista com os nomes

        nome_completo = ' '.join(lista_nomes)       # junta os nomes em uma unica string

        print(f'{nome_completo} - {media:.2f}')     # exibe o nome e media do aluno