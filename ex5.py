"""Abra o arquivo de texto criado no exercício anterior. Leia o conteúdo do arquivo e mostre o somatório
de todos os números contidos no arquivo."""

with open('numeros.txt', 'r') as arquivo:
    soma = 0
    for linha in arquivo:
        try:
            soma += int(linha)
        except ValueError:
            print(f'Valor não inteiro: {linha}')

print(f'Somátorio: {soma}')
