"""MANIPULAÇÃO DE ARQUIVOS DE TEXTO


MANIPULAÇÃO DE ARQUIVOS
▪ A manipulação de arquivos em Python é um recurso
poderoso e versátil que pode ser usado para realizar
uma ampla gama de operações.
▪ Exemplos:
▪ Armazenar dados de forma persistente
▪ Criar arquivos de log
▪ Integrar diferentes aplicações


MANIPULAÇÃO DE ARQUIVOS
▪ Antes de realizar qualquer operação no arquivo,
como leitura ou gravação, primeiro temos que abrir
esse arquivo.
▪ Para isso, devemos usar a função open()
▪ Parâmetros:
▪ caminho e nome do arquivo
▪ modo de abertura"""


"""MANIPULAÇÃO DE ARQUIVOS
▪ Modos básicos de abertura:
r
Abre um arquivo existente para uma operação de leitura de
dados.
Se o arquivo não for localizado, irá gerar uma exceção.
w
Abre um arquivo para uma operação de escrita de dados.
Se o arquivo já existir, ele será substituído.
Se o arquivo não existir, ele será criado.
a
abra um arquivo para operação de anexar dados.
Se o arquivo já existir, ele não será substituído.
Se o arquivo não existir, ele será criado."""


"""LEITURA DE ARQUIVOS
▪ Exemplo 1: Ler o conteúdo de um arquivo e copiar
todos os caracteres para uma string.

Exemplo 2: Ler o conteúdo de um arquivo e utilizar um
loop para percorrer cada linha presente no arquivo.

Exemplo 3: Criar um arquivo e escrever um texto no
arquivo criado.
▪ Quando o arquivo é aberto em modo 'w', caso o arquivo já
exista, ele será sobrescrito.

Exemplo 4: Criar um arquivo e escrever dados
informados pelo usuário.
▪ Quando o arquivo é aberto em modo 'w', caso o arquivo já
exista, ele será sobrescrito.

▪ Exemplo 5: Adicionar texto em um arquivo existente.
▪ Quando o arquivo é aberto em modo 'a', o texto será
adicionado ao final do arquivo existente.


FECHANDO UM ARQUIVO
▪ A função close() fecha o arquivo e libera o espaço
de memória ocupado por esse arquivo.
▪ Deve ser usado quando o arquivo não é mais
necessário ou se for aberto em um modo de arquivo
diferente.


UTILIZANDO A INSTRUÇÃO WITH
▪ A instrução with define que um arquivo está aberto
enquanto o programa estiver indentado dentro do
bloco with.
▪ Após o bloco with, o arquivo é automaticamente
fechado.


TRATANDO CARACTERES ESPECIAIS
▪ Para tratar corretamente caracteres especiais, deve
ser utilizado o parâmetro encoding para definir a
codificação do arquivo como UTF-8"""
