"""Solicite ao usuário diversos números inteiros (até que seja digitado o número zero). Armazene os
números pares em um arquivo e os números ímpares em outro arquivo."""

with open('pares.txt', 'w') as pares, open('impares.txt', 'w') as impares:
    while True:
        numero = int(input('Numero: '))
        if numero == 0:
            break
        if numero % 2 == 0:
            pares.write(f'{numero}\n')
        else:
            impares.write(f'{numero}\n')