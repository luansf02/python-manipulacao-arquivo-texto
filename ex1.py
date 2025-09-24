"""Exercício 1
Considere que o arquivo “ips.txt” apresenta uma listagem com os endereços IPs que acessaram um site.
Veja abaixo um exemplo de arquivo de texto nesse formato:
203.0.113.1
198.51.100.2
203.0.113.3
198.51.100.4
203.0.113.5
A partir desse arquivo, gere um novo arquivo com uma listagem de IPs únicos (sem valores repetidos)."""

with open('ips.txt', 'r') as arquivo1, open('ips_unicos.txt', 'w') as arquivo2:
    lista = arquivo1.readlines()
    conjunto = set(lista)
    arquivo2.writelines(conjunto)
