"""Exercício 3
Considere o arquivo “foods.txt”, onde cada linha possui três campos:
NAME,ID,FAVORITEFOOD
Veja abaixo um exemplo de arquivo de texto nesse formato:
Michael Johnson,3,steak
Emily Davis,4,ice cream
William Brown,5,pasta
Sarah Miller,6,tacos
Daniel Taylor,7,burgers
Escreve um programa que leia esse arquivo e informe o alimento preferido pela maioria das pessoas."""

with (open('foods.txt', 'r', encoding='utf-8') as arquivo):
    dicionario = {}
    for linha in arquivo:
        lista = linha.replace('\n', '').split(',')
        print(lista)
        if lista[2] in dicionario:
            dicionario[lista[2]] += 1
        else:
            dicionario[lista[2]] = 1
    print(dicionario)

    maior = 0
    nome = ''
    for chave, valor in dicionario.items():
        if valor > maior:
            maior = valor
            nome = chave
    print(f'{nome} - {maior}')