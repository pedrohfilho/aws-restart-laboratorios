# Laboratório 141 – [Desafio] Exercício Python

## O problema

O desafio pedia um programa em Python que mostrasse todos os números primos entre 1 e 250, gravasse esses números em um arquivo chamado `results.txt`, e que eu testasse a saída e salvasse o script anotando o caminho absoluto dele. Não havia um passo a passo pronto: era preciso decidir como resolver.

## Como eu pensei

Um número primo é aquele maior que 1 que só é divisível por 1 e por ele mesmo. Então o que eu precisava era de duas coisas: uma forma de verificar se um número é primo e um laço que passasse por todos os números de 1 a 250 usando essa verificação.

## Como eu resolvi, passo a passo

1. Conectei no Linux Host pelo SSH (PuTTY), como nos laboratórios anteriores, e abri um arquivo novo com o editor de texto para escrever o script.

2. Criei uma função `isPrime(number)`. Primeiro ela descarta os números menores que 2, que não são primos (isso elimina o 1). Depois testa os divisores de 2 até a raiz quadrada do número. Se algum deles dividir o número sem deixar resto, a função devolve falso. Se nenhum dividir, devolve verdadeiro. Testar só até a raiz quadrada basta, porque se um número tem um divisor maior que a raiz, ele também tem um menor, que já teria sido encontrado.

3. Criei uma lista vazia chamada `primes` e um laço `for` de 1 a 250 (`range(1, 251)`, porque o último valor do range não entra). Para cada número, chamo a função; se for primo, imprimo na tela e adiciono na lista.

4. Depois do laço, abri o arquivo `results.txt` em modo de escrita e gravei um primo por linha. Usei `with open`, que fecha o arquivo sozinho no final.

5. Por fim, imprimi o total de primos encontrados, para ter uma forma rápida de conferir o resultado.

## O script

```python
import math


def isPrime(number):
    if number < 2:
        return False
    for divisor in range(2, int(math.sqrt(number)) + 1):
        if number % divisor == 0:
            return False
    return True


primes = []

for number in range(1, 251):
    if isPrime(number):
        primes.append(number)
        print(number)

with open("results.txt", "w") as resultsFile:
    for prime in primes:
        resultsFile.write(str(prime) + "\n")

print("Total de números primos encontrados: " + str(len(primes)))
```

## Teste

Executei o script com `python3` e conferi:

- A tela mostrou os primos começando em 2, 3, 5 e terminando em 233, 239, 241.
- O total foi de 53 números primos, que é a quantidade conhecida de primos até 250.
- O `results.txt` ficou com 53 linhas, uma para cada primo, e o conteúdo bateu com o que apareceu na tela. Conferi com `cat results.txt` e `wc -l results.txt`.

Lista gerada: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233, 239 e 241.

## Caminho absoluto do script

O caminho absoluto é o que o comando `pwd` mostra na pasta onde salvei o arquivo, somado ao nome do script. É esse caminho completo, e não só o nome do arquivo, que o laboratório pede para anotar.

## O que aprendi

- Como transformar uma definição matemática em uma função com retorno verdadeiro ou falso.
- Que `range` não inclui o último valor, então para chegar até 250 é preciso usar 251.
- Que testar divisores só até a raiz quadrada reduz bastante o trabalho do programa.
- Como gravar o resultado de um programa em arquivo e conferir se o arquivo bate com o que apareceu na tela.
