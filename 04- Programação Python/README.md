# Programação em Python: guia dos laboratórios

Guia dos 17 laboratórios de Python do AWS re/Start, na ordem do curso. Cada laboratório traz o objetivo, os passos, o código e a saída esperada.

## Laboratórios

| Nº | Laboratório | Tema |
|---|---|---|
| 1 | Criar um programa Hello, World | Primeiro programa e versões do Python |
| 2 | Trabalhar com tipos de dados numéricos | `int`, `float`, `complex` e `bool` |
| 3 | Trabalhar com o tipo de dados string | Strings, concatenação, entrada e formatação |
| 4 | Trabalhar com listas, tuplas e dicionários | Coleções |
| 5 | Categorizar valores | Lista de tipos mistos e loop `for` |
| 6 | Trabalhar com tipos de dados compostos | CSV, dicionário dentro de lista, `deepcopy` |
| 7 | Trabalhar com condicionais | `if`, `elif` e `else` |
| 8 | Trabalhar com loops | `while` e `for` |
| 9 | Criar um repositório Git | GitHub: conta, repositório e download |
| 10 | Preparar a análise de insulina com Python | Limpeza da sequência de proteína |
| 11 | Sequência de string e peso numérico da insulina | Variáveis, comentários e cálculo de peso |
| 12 | Calcular a carga líquida da insulina | Listas, dicionários e loop `while` |
| 13 | Usar funções para implementar uma cifra de César | Funções definidas pelo usuário |
| 14 | Manipuladores de arquivo e módulos | JSON, módulos e `try/except` |
| 15 | Administração de sistemas com Python | `os.system()` e `subprocess.run()` |
| 16 | Usar o depurador | Depurador do VS Code |
| 17 | Depurar o programa de cifra de César | Quatro versões com bug |

## Passos comuns a todos os laboratórios

Estes passos se repetem em todos os laboratórios que usam o VS Code IDE. Nos laboratórios abaixo, eles aparecem só como "preparar o ambiente".

1. Abrir o laboratório e escolher **Start Lab**. Esperar o status `ready` e fechar o painel.
2. Escolher **AWS** no topo das instruções para abrir o Console de Gerenciamento da AWS em uma nova aba. Se a aba não abrir, permitir pop-ups no navegador.
3. Copiar o valor de **LabIDEURL** do painel à esquerda, colar em uma nova aba e informar o valor de **LabIDEPassword** como senha. O VS Code IDE abre.
4. Criar o arquivo do exercício: **File > New File** e depois **File > Save As...**, com o nome indicado (extensão `.py`), dentro do diretório `/home/ec2-user/environment`.
5. Abrir o terminal em **Terminal > New Terminal**. O comando `pwd` mostra o diretório atual, que deve ser `/home/ec2-user/environment`, e o arquivo criado deve aparecer ali.
6. Executar um arquivo no terminal com `python3 nome-do-arquivo.py`.
7. Ao terminar, escolher **End Lab** no topo da página e confirmar com **Yes**.

O ambiente dos laboratórios usa Python 3.11.

---

## Laboratório 1: Criar um programa Hello, World

**Objetivo:** escrever o primeiro programa em Python.

1. Preparar o ambiente. Nome sugerido do arquivo: `hello-world.py`.
2. Conferir as versões do Python no terminal:

```bash
python --version
python2 --version
python3 --version
```

Resultado esperado: `python` e `python3` mostram Python 3.11, e `python2` mostra `command not found`.

3. No arquivo, escrever o código e salvar:

```python
print("Hello, World")
```

4. Executar com `python3 hello-world.py`.

Saída esperada:

```
Hello, World
```

---

## Laboratório 2: Trabalhar com tipos de dados numéricos

**Objetivo:** usar o shell do Python e os tipos `int`, `float`, `complex` e `bool`. Nome sugerido do arquivo: `numeric-data.py`.

### Exercício 1: shell do Python

1. No terminal, iniciar o shell com `python3`. O prompt `>>>` indica que o shell está pronto.
2. Executar as quatro operações:

```python
2 + 2    # resultado: 4
4 - 2    # resultado: 2
2 * 2    # resultado: 4
4 / 2    # resultado: 2.0
```

O texto do laboratório repete `2 + 2` no passo da multiplicação, mas a multiplicação usa o símbolo `*`.

3. Sair do shell com `quit()`.

### Exercício 2: tipo `int`

No arquivo, escrever e executar:

```python
print("Python has three numeric types: int, float, and complex")
myValue = 1
print(myValue)
print(type(myValue))
print(str(myValue) + " is of the data type " + str(type(myValue)))
```

A função `str()` converte o número em texto, o que permite concatenar com outra string.

### Exercícios 3, 4 e 5: `float`, `complex` e `bool`

Para cada tipo, acrescentar ao arquivo as quatro linhas abaixo trocando o valor de `myValue`, salvar e executar:

```python
myValue = 3.14      # float
myValue = 5j        # complex
myValue = True      # bool (depois, myValue = False)
```

```python
print(myValue)
print(type(myValue))
print(str(myValue) + " is of the data type " + str(type(myValue)))
```

Saída esperada ao final:

```
Python has three numeric types: int, float, and complex
1
<class 'int'>
1 is of the data type <class 'int'>
3.14
<class 'float'>
3.14 is of the data type <class 'float'>
5j
<class 'complex'>
5j is of the data type <class 'complex'>
True
<class 'bool'>
True is of the data type <class 'bool'>
False
<class 'bool'>
False is of the data type <class 'bool'>
```

O tipo `bool` é, na prática, um subtipo de `int`: `True` equivale a 1 e `False` equivale a 0.

---

## Laboratório 3: Trabalhar com o tipo de dados string

**Objetivo:** usar strings, concatenação, entrada do usuário e formatação de saída. Nome sugerido do arquivo: `string-data-type.py`.

1. **Exercício 1, string:** escrever e executar.

```python
myString = "This is a string."
print(myString)
print(type(myString))
print(myString + " is of the data type " + str(type(myString)))
```

2. **Exercício 2, concatenação:** o sinal `+` junta strings.

```python
firstString = "water"
thirdString = firstString + "fall"
print(thirdString)
```

Resultado: `waterfall`.

3. **Exercício 3, entrada:** `input()` pausa o programa até o usuário digitar e apertar ENTER.

```python
name = input("What is your name? ")
print(name)
```

4. **Exercício 4, formatação:** pedir mais dados e montar a frase com `format()`, onde cada `{}` é substituído, na ordem, pelas variáveis.

```python
color = input("What is your favorite color?  ")
animal = input("What is your favorite animal?  ")
print("{}, you like a {} {}!".format(name, color, animal))
```

Saída esperada ao final (com as respostas Maria, blue e dog):

```
This is a string.
<class 'str'>
This is a string. is of the data type <class 'str'>
waterfall
What is your name? Maria
Maria
What is your favorite color?  blue
What is your favorite animal?  dog
Maria, you like a blue dog!
```

---

## Laboratório 4: Trabalhar com listas, tuplas e dicionários

**Objetivo:** usar as três coleções do Python. Nome sugerido do arquivo: `collections.py`.

### Exercício 1: lista

Uma lista usa colchetes, é acessada por posição (que começa em 0) e pode ser alterada.

```python
myFruitList = ["apple", "banana", "cherry"]
print(myFruitList)
print(type(myFruitList))
print(myFruitList[0])
print(myFruitList[1])
print(myFruitList[2])
myFruitList[2] = "orange"
print(myFruitList)
```

### Exercício 2: tupla

Uma tupla usa parênteses e não pode ser alterada depois de criada (é imutável).

```python
myFinalAnswerTuple = ("apple", "banana", "pineapple")
print(myFinalAnswerTuple)
print(type(myFinalAnswerTuple))
print(myFinalAnswerTuple[0])
print(myFinalAnswerTuple[1])
print(myFinalAnswerTuple[2])
```

### Exercício 3: dicionário

Um dicionário guarda pares de chave e valor, e é acessado pela chave.

```python
myFavoriteFruitDictionary = {
  "Akua" : "apple",
  "Saanvi" : "banana",
  "Paulo" : "pineapple"
}
print(myFavoriteFruitDictionary)
print(type(myFavoriteFruitDictionary))
print(myFavoriteFruitDictionary["Akua"])
print(myFavoriteFruitDictionary["Saanvi"])
print(myFavoriteFruitDictionary["Paulo"])
```

Saída esperada ao final:

```
['apple', 'banana', 'cherry']
<class 'list'>
apple
banana
cherry
['apple', 'banana', 'orange']
('apple', 'banana', 'pineapple')
<class 'tuple'>
apple
banana
pineapple
{'Akua': 'apple', 'Saanvi': 'banana', 'Paulo': 'pineapple'}
<class 'dict'>
apple
banana
pineapple
```

---

## Laboratório 5: Categorizar valores

**Objetivo:** criar uma lista com tipos misturados e percorrer com um loop `for`. Nome sugerido do arquivo: `categorize-values.py`.

```python
myMixedTypeList = [45, 290578, 1.02, True, "My dog is on the bed.", "45"]

for item in myMixedTypeList:
    print("{} is of the data type {}".format(item, type(item)))
```

Saída esperada:

```
45 is of the data type <class 'int'>
290578 is of the data type <class 'int'>
1.02 is of the data type <class 'float'>
True is of the data type <class 'bool'>
My dog is on the bed. is of the data type <class 'str'>
45 is of the data type <class 'str'>
```

Observação: o último item é a string `"45"` (entre aspas), por isso o tipo é `str` e não `int`. O Python aceita tipos diferentes na mesma lista.

---

## Laboratório 6: Trabalhar com tipos de dados compostos

**Objetivo:** ler um arquivo CSV e guardar cada linha como um dicionário dentro de uma lista. Nome sugerido do arquivo: `composite-data.py`.

### Preparar os dados

Criar o arquivo `car_fleet.csv` no mesmo diretório, com este conteúdo:

```
vin,make,model,year,range,topSpeed,zeroSixty,mileage
TMX20122,AnyCompany Motors, Coupe, 2012, 335, 155, 4.1, 50000
TM320163,AnyCompany Motors, Sedan, 2016, 240, 140, 5.2, 20000
TMX20121,AnyCompany Motors, SUV, 2012, 295, 155, 4.7, 100000
TMX20204,AnyCompany Motors, Truck, 2020, 300, 155, 3.5, 0
```

Se aparecer o aviso `Native Clipboard Unavailable`, copiar e colar com o teclado (CTRL+C e CTRL+V) em vez do menu do navegador.

### Programa

1. Importar os módulos `csv` (leitura do arquivo) e `copy` (cópia profunda), definir o dicionário-modelo e a lista vazia:

```python
import csv
import copy

myVehicle = {
    "vin" : "<empty>",
    "make" : "<empty>",
    "model" : "<empty>",
    "year" : 0,
    "range" : 0,
    "topSpeed" : 0,
    "zeroSixty" : 0.0,
    "mileage" : 0
}

for key, value in myVehicle.items():
    print("{} : {}".format(key, value))

myInventoryList = []
```

2. Ler o CSV, copiar o dicionário-modelo para cada linha e guardar na lista:

```python
with open('car_fleet.csv') as csvFile:
    csvReader = csv.reader(csvFile, delimiter=',')
    lineCount = 0
    for row in csvReader:
        if lineCount == 0:
            print(f'Column names are: {", ".join(row)}')
            lineCount += 1
        else:
            print(f'vin: {row[0]} make: {row[1]}, model: {row[2]}, year: {row[3]}, range: {row[4]}, topSpeed: {row[5]}, zeroSixty: {row[6]}, mileage: {row[7]}')
            currentVehicle = copy.deepcopy(myVehicle)
            currentVehicle["vin"] = row[0]
            currentVehicle["make"] = row[1]
            currentVehicle["model"] = row[2]
            currentVehicle["year"] = row[3]
            currentVehicle["range"] = row[4]
            currentVehicle["topSpeed"] = row[5]
            currentVehicle["zeroSixty"] = row[6]
            currentVehicle["mileage"] = row[7]
            myInventoryList.append(currentVehicle)
            lineCount += 1
    print(f'Processed {lineCount} lines.')
```

3. Imprimir o inventário guardado na lista:

```python
for myCarProperties in myInventoryList:
    for key, value in myCarProperties.items():
        print("{} : {}".format(key, value))
        print("-----")
```

Pontos para entender:

- `with open(...)` mantém o arquivo aberto durante o bloco e o fecha sozinho no fim.
- `copy.deepcopy(myVehicle)` cria uma cópia nova do dicionário a cada linha. Sem ela, todos os itens da lista apontariam para o mesmo dicionário e só o último carro apareceria.
- O programa termina com `Processed 5 lines.` (1 linha de cabeçalho e 4 carros).

---

## Laboratório 7: Trabalhar com condicionais

**Objetivo:** criar caminhos diferentes no programa com `if`, `else` e `elif`. Nome sugerido do arquivo: `conditionals.py`.

### Exercícios 1 e 2: `if` e `else`

O recuo (4 espaços) define o que pertence ao `if`. O símbolo `==` compara se dois valores são iguais.

```python
userReply = input("Do you need to ship a package? (Enter yes or no) ")
if userReply == "yes":
    print("We can help you ship that package!")
else:
    print("Please come back when you need to ship a package. Thank you.")
```

Testar duas vezes, respondendo `yes` e depois `no`. Sem o `else`, a resposta `no` não imprime nada.

### Exercício 3: `elif`

O `elif` (else if) fica depois do `if` e antes do `else`. Só um caminho é executado por vez.

```python
userReply = input("Would you like to buy stamps, buy an envelope, or make a copy? (Enter stamps, envelope, or copy) ")
if userReply == "stamps":
    print("We have many stamp designs to choose from.")
elif userReply == "envelope":
    print("We have many envelope sizes to choose from.")
elif userReply == "copy":
    copies = input("How many copies would you like? (Enter a number) ")
    print("Here are {} copies.".format(copies))
else:
    print("Thank you, please come again.")
```

Executar várias vezes testando: `no`, `stamps`, `yes`, `envelope` e `copy` (com resposta `2`). Cada resposta leva a um caminho diferente.

---

## Laboratório 8: Trabalhar com loops

**Objetivo:** usar os loops `while` e `for`.

### Exercício 1: `while`, jogo de adivinhar o número

Nome sugerido do arquivo: `while-loop.py`.

```python
import random

print("Welcome to Guess the Number!")
print("The rules are simple. I will think of a number, and you will try to guess it.")

number = random.randint(1, 10)
isGuessRight = False

while isGuessRight != True:
    guess = input("Guess a number between 1 and 10: ")
    if int(guess) == number:
        print("You guessed {}. That is correct! You win!".format(guess))
        isGuessRight = True
    else:
        print("You guessed {}. Sorry, that isn't it. Try again.".format(guess))
```

- Por convenção, os `import` ficam no topo do arquivo.
- Antes de executar, o laboratório sugere escrever a lógica em frases (pseudocódigo): se ainda não acertou, entra no loop, pede um palpite, compara, informa se acertou e sai, ou informa que errou e repete.
- Comentários começam com `#` e são ignorados pelo Python. Vale comentar o próprio código.

### Exercício 2: `for`, contar até 10

Criar um segundo arquivo, `for-loop.py`:

```python
print("Count to 10!")

for x in range(0, 11):
    print(x)
```

`range(0, 11)` gera de 0 a 10, porque o número final não é incluído. A cada volta, `x` recebe o próximo valor e o `print` o mostra.

---

## Laboratório 9: Criar um repositório Git

**Objetivo:** baixar os arquivos dos laboratórios anteriores, criar uma conta no GitHub e guardar os arquivos em um repositório.

1. **Baixar os arquivos:** no VS Code IDE, clicar com o botão direito na pasta no painel Explorer e escolher **Download**. Extrair o arquivo compactado na máquina local.
2. **Criar a conta:** acessar `https://www.github.com` e criar uma conta gratuita.
3. **Ler o guia Hello World do GitHub**, que explica como criar um repositório.
4. **Criar o repositório:** com a conta logada, escolher **New**, dar um nome (por exemplo, `aws_restart`), marcar **Private** e marcar a opção de inicializar com um README.
5. **Enviar os arquivos:** na página do repositório, escolher **Upload files** e enviar os arquivos extraídos no passo 1.
6. **Baixar o repositório:** escolher o botão de código, **Download ZIP**, salvar em uma pasta `aws_restart` na máquina local e extrair para conferir os arquivos.

---

## Laboratório 10: Preparar a análise de insulina com Python

**Objetivo:** obter a sequência de proteína da pré-proinsulina humana e separar as partes que formam a insulina. Nome sugerido do arquivo: `analyze-insulin.py`.

### Exercício 1: obter a sequência

1. Acessar `https://ncbi.nlm.nih.gov`.
2. No menu ao lado da barra de pesquisa, selecionar **Protein**, pesquisar `human insulin` e abrir o resultado **insulin [Homo sapiens]**.
3. Na parte de baixo do registro, copiar a sequência que começa em `ORIGIN` e termina em `//`.
4. No VS Code IDE, criar o arquivo `preproinsulin-seq.txt` e colar a sequência:

```
ORIGIN
        1 malwmrllpl lallalwgpd paaafvnqhl cgshlvealy lvcgergffy tpktrreaed
       61 lqvgqvelgg gpgagslqpl alegslqkrg iveqcctsic slyqlenycn
//
```

### Bônus: limpar o arquivo com regex

Manter só as letras minúsculas da sequência, removendo `ORIGIN`, números, `//`, espaços e quebras de linha:

```python
import re

with open('preproinsulin-seq.txt') as f:
    text = f.read()

clean = re.sub(r'[^a-z]', '', text)
print(len(clean))   # deve ser 110
```

### Exercício 2: separar as partes da insulina

1. Criar `preproinsulin-seq-clean.txt` com a sequência limpa, sem `ORIGIN`, números, `//`, espaços e quebras de linha. Deve ter 110 caracteres, todos em minúsculas.
2. Criar um arquivo para cada parte, com a faixa de aminoácidos e o tamanho esperado:

| Arquivo | Aminoácidos | Caracteres |
|---|---|---|
| `lsinsulin-seq-clean.txt` | 1 a 24 | 24 |
| `binsulin-seq-clean.txt` | 25 a 54 | 30 |
| `cinsulin-seq-clean.txt` | 55 a 89 | 35 |
| `ainsulin-seq-clean.txt` | 90 a 110 | 21 |

Conteúdo esperado de cada parte:

```
lsinsulin: malwmrllpllallalwgpdpaaa
binsulin:  fvnqhlcgshlvealylvcgergffytpkt
cinsulin:  rreaedlqvgqvelgggpgagslqplalegslqkr
ainsulin:  giveqcctsicslyqlenycn
```

A insulina processada é formada pelas partes B (25 a 54) e A (90 a 110). A parte C é removida no processamento.

Discussão do laboratório: para um arquivo só, limpar manualmente costuma ser mais rápido do que programar a limpeza. Com milhares de arquivos, a automação compensa.

---

## Laboratório 11: Trabalhar com a sequência de string e o peso numérico da insulina

**Objetivo:** guardar as sequências em variáveis, imprimir no console, comentar o código e calcular o peso molecular aproximado. Nome sugerido do arquivo: `string-insulin.py`.

1. Começar o arquivo com comentários: a versão do Python e a codificação.

```python
# Python 3.11
# coding: utf-8
```

2. Guardar a sequência da pré-proinsulina. A barra invertida `\` quebra a linha para respeitar o limite de 79 caracteres do guia de estilo PEP 8.

```python
# Store the human preproinsulin sequence in a variable called preproInsulin:
preproInsulin = "malwmrllpllallalwgpdpaaafvnqhlcgshlvealylvcgergffytpktr" \
"reaedlqvgqvelgggpgagslqplalegslqkrgiveqcctsicslyqlenycn"
```

3. Guardar as demais partes e juntar B e A em `insulin`. Nomes de variáveis começam em minúscula e seguem o padrão `camelCase`.

```python
# Store the remaining sequence elements of human insulin in variables:
lsInsulin = "malwmrllpllallalwgpdpaaa"
bInsulin = "fvnqhlcgshlvealylvcgergffytpkt"
aInsulin = "giveqcctsicslyqlenycn"
cInsulin = "rreaedlqvgqvelgggpgagslqplalegslqkr"
insulin = bInsulin + aInsulin
```

4. Imprimir no console:

```python
# Printing "the sequence of human insulin" to console using successive print() commands:
print("The sequence of human preproinsulin:")
print(preproInsulin)

# Printing to console using concatenated strings inside the print function (one-liner):
print("The sequence of human insulin, chain a: " + aInsulin)
```

O `print()` também aceita vários argumentos separados por vírgula: `print("The sequence of human insulin, chain a:", aInsulin)`.

5. Calcular o peso molecular aproximado (ao final do arquivo):

```python
# Calculating the molecular weight of insulin
# Creating a list of the amino acid (AA) weights
aaWeights = {'A': 89.09, 'C': 121.16, 'D': 133.10, 'E': 147.13, 'F': 165.19,
'G': 75.07, 'H': 155.16, 'I': 131.17, 'K': 146.19, 'L': 131.17, 'M': 149.21,
'N': 132.12, 'P': 115.13, 'Q': 146.15, 'R': 174.20, 'S': 105.09, 'T': 119.12,
'V': 117.15, 'W': 204.23, 'Y': 181.19}
# Count the number of each amino acids
aaCountInsulin = ({x: float(insulin.upper().count(x)) for x in ['A', 'C',
'D', 'E', 'F', 'G', 'H', 'I', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T',
'V', 'W', 'Y']})
# Multiply the count by the weights
molecularWeightInsulin = sum({x: (aaCountInsulin[x]*aaWeights[x]) for x in
['A', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'K', 'L', 'M', 'N', 'P', 'Q', 'R',
'S', 'T', 'V', 'W', 'Y']}.values())
print("The rough molecular weight of insulin: " +
str(molecularWeightInsulin))
```

6. Calcular o percentual de erro em relação ao peso real da insulina humana (5807,63):

```python
molecularWeightInsulinActual = 5807.63
print("Error percentage: " + str(((molecularWeightInsulin - molecularWeightInsulinActual)/molecularWeightInsulinActual)*100))
```

Resultado esperado: peso calculado de aproximadamente 6696,42 e erro de aproximadamente 15,30%. O programa passa do valor real porque ignora certas ligações e o processamento pós-traducional.

Ao concatenar texto com um número, é preciso converter o número com `str()`. Essa conversão de tipo se chama casting.

---

## Laboratório 12: Calcular a carga líquida da insulina usando listas e loops

**Objetivo:** calcular a carga líquida da insulina do pH 0 ao pH 14. Nome sugerido do arquivo: `net-charge.py`.

1. Começar o arquivo com as variáveis do laboratório anterior:

```python
# Python 3.11
# coding: utf-8
# Store the human preproinsulin sequence in a variable called preproInsulin:
preproInsulin = "malwmrllpllallalwgpdpaaafvnqhlcgshlvealylvcgergffytpktrreaedlqvgqvelgggpgagslqplalegslqkrgiveqcctsicslyqlenycn"
# Store the remaining sequence elements of human insulin in variables:
lsInsulin = "malwmrllpllallalwgpdpaaa"
bInsulin = "fvnqhlcgshlvealylvcgergffytpkt"
aInsulin = "giveqcctsicslyqlenycn"
cInsulin = "rreaedlqvgqvelgggpgagslqplalegslqkr"
insulin = bInsulin + aInsulin
```

2. Criar o dicionário com os valores de pKa. Só os aminoácidos Y, C, K, H, R, D e E contribuem para a carga líquida.

```python
pKR = {'y': 10.07, 'c': 8.18, 'k': 10.53, 'h': 6.00, 'r': 12.48, 'd': 3.65, 'e': 4.25}
```

3. Contar cada aminoácido com `count()` e uma compreensão de dicionário:

```python
seqCount = ({x: float(insulin.count(x)) for x in ['y', 'c', 'k', 'h', 'r', 'd', 'e']})
```

A sequência está em minúsculas, então a contagem usa letras minúsculas. Contar com `"Y"` maiúsculo dá 0.

4. Calcular e imprimir a carga líquida com um loop `while`, aumentando o pH de 1 em 1. Tudo dentro do loop precisa estar com o recuo correto, porque um espaço fora do lugar gera erro.

```python
pH = 0
while (pH <= 14):
    netCharge = (
        +(sum({x: ((seqCount[x]*(10**pKR[x]))/((10**pH)+(10**pKR[x]))) \
        for x in ['k', 'h', 'r']}.values()))
        -(sum({x: ((seqCount[x]*(10**pH))/((10**pH)+(10**pKR[x]))) \
        for x in ['y', 'c', 'd', 'e']}.values())))
    print('{0:.2f}'.format(pH), netCharge)
    pH += 1
```

Valores esperados (arredondados): a carga começa em cerca de 4,00 no pH 0, passa por zero entre o pH 5 e o pH 6 e termina em cerca de −13,97 no pH 14.

| pH | Carga líquida |
|---|---|
| 0 | 4,00 |
| 4 | 2,54 |
| 5 | 0,42 |
| 6 | −0,97 |
| 8 | −4,40 |
| 10 | −9,98 |
| 14 | −13,97 |

---

## Laboratório 13: Usar funções para implementar uma cifra de César

**Objetivo:** criar funções definidas pelo usuário e combiná-las em um programa que criptografa e descriptografa mensagens. Nome sugerido do arquivo: `caesar-cipher.py`.

A cifra de César desloca cada letra por um número de posições no alfabeto (a chave, de 1 a 25). Para poder deslocar além do Z, o alfabeto é duplicado.

1. **Duplicar o alfabeto:**

```python
def getDoubleAlphabet(alphabet):
    doubleAlphabet = alphabet + alphabet
    return doubleAlphabet
```

2. **Pedir a mensagem:**

```python
def getMessage():
    stringToEncrypt = input("Please enter a message to encrypt: ")
    return stringToEncrypt
```

3. **Pedir a chave:**

```python
def getCipherKey():
    shiftAmount = input("Please enter a key (whole number from 1-25): ")
    return shiftAmount
```

4. **Criptografar.** A lógica: percorrer cada letra, achar a posição no alfabeto, somar a chave e, se a letra existir no alfabeto, trocar pela nova; senão, manter o caractere.

```python
def encryptMessage(message, cipherKey, alphabet):
    encryptedMessage = ""
    uppercaseMessage = ""
    uppercaseMessage = message.upper()
    for currentCharacter in uppercaseMessage:
        position = alphabet.find(currentCharacter)
        newPosition = position + int(cipherKey)
        if currentCharacter in alphabet:
            encryptedMessage = encryptedMessage + alphabet[newPosition]
        else:
            encryptedMessage = encryptedMessage + currentCharacter
    return encryptedMessage
```

5. **Descriptografar**, reaproveitando a função anterior com a chave negativa:

```python
def decryptMessage(message, cipherKey, alphabet):
    decryptKey = -1 * int(cipherKey)
    return encryptMessage(message, decryptKey, alphabet)
```

6. **Função principal:**

```python
def runCaesarCipherProgram():
    myAlphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    print(f'Alphabet: {myAlphabet}')
    myAlphabet2 = getDoubleAlphabet(myAlphabet)
    print(f'Alphabet2: {myAlphabet2}')
    myMessage = getMessage()
    print(myMessage)
    myCipherKey = getCipherKey()
    print(myCipherKey)
    myEncryptedMessage = encryptMessage(myMessage, myCipherKey, myAlphabet2)
    print(f'Encrypted Message: {myEncryptedMessage}')
    myDecryptedMessage = decryptMessage(myEncryptedMessage, myCipherKey, myAlphabet2)
    print(f'Decrypted Message: {myDecryptedMessage}')
```

7. **Chamar a função.** Ao executar só com as definições, nada acontece, porque uma função só roda quando é chamada. Acrescentar ao final do arquivo:

```python
runCaesarCipherProgram()
```

Saída esperada (mensagem `new message`, chave `4`):

```
Alphabet: ABCDEFGHIJKLMNOPQRSTUVWXYZ
Alphabet2: ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIJKLMNOPQRSTUVWXYZ
Please enter a message to encrypt: new message
new message
Please enter a key (whole number from 1-25): 4
4
Encrypted Message: RIA QIWWEKI
Decrypted Message: NEW MESSAGE
```

Executar de novo com outras mensagens e chaves.

---

## Laboratório 14: Criar manipuladores de arquivo e módulos para recuperar informações sobre insulina

**Objetivo:** criar um módulo que lê um arquivo JSON e usá-lo em um programa que calcula o peso molecular. Arquivos: `calc_weight_json.py`, `jsonFileHandler.py` e a pasta `files`.

### Exercício 1: arquivo de dados JSON

Criar a pasta `files` e dentro dela o arquivo `insulin.json`:

```json
{
   "molecules":{
      "lsInsulin":"malwmrllpllallalwgpdpaaa",
      "bInsulin":"fvnqhlcgshlvealylvcgergffytpkt",
      "aInsulin":"giveqcctsicslyqlenycn",
      "cInsulin":"rreaedlqvgqvelgggpgagslqplalegslqkr"
   },
   "weights":{
      "A":89.09, "C":121.16, "D":133.10, "E":147.13, "F":165.19,
      "G":75.07, "H":155.16, "I":131.17, "K":146.19, "L":131.17,
      "M":149.21, "N":132.12, "P":115.13, "Q":146.15, "R":174.20,
      "S":105.09, "T":119.12, "V":117.15, "W":204.23, "Y":181.19
   },
   "molecularWeightInsulinActual":5807.63
}
```

### Exercício 2: módulo manipulador de arquivo

Em `jsonFileHandler.py`, a função recebe o nome do arquivo, lê o JSON com `json.load` e devolve os dados como dicionário. O bloco `try/except` evita que o programa quebre se o arquivo não puder ser aberto: nesse caso, imprime um aviso e devolve uma string vazia.

```python
import json

def readJsonFile(fileName):
    data = ""
    try:
        with open(fileName) as json_file:
            data = json.load(json_file)
    except IOError:
        print("Could not read file")
    return data
```

### Exercício 3: programa principal

Em `calc_weight_json.py`, importar o módulo, ler os dados e calcular o peso:

```python
import jsonFileHandler

data = jsonFileHandler.readJsonFile('files/insulin.json')

if data != "":
    bInsulin = data['molecules']['bInsulin']
    aInsulin = data['molecules']['aInsulin']
    insulin = bInsulin + aInsulin
    molecularWeightInsulinActual = data['molecularWeightInsulinActual']
    print('bInsulin: ' + bInsulin)
    print('aInsulin: ' + aInsulin)
    print('molecularWeightInsulinActual: ' + str(molecularWeightInsulinActual))

    # Calculating the molecular weight of insulin
    # Getting a list of the amino acid (AA) weights
    aaWeights = data['weights']
    # Count the number of each amino acids
    aaCountInsulin = ({x: float(insulin.upper().count(x)) for x in ['A','C','D','E','F','G','H','I','K','L','M','N','P','Q','R','S','T','V','W','Y']})
    # Multiply the count by the weights
    molecularWeightInsulin = sum({x: (aaCountInsulin[x]*aaWeights[x]) for x in
    ['A','C','D','E','F','G','H','I','K','L','M','N','P','Q','R','S','T','V','W','Y']}.values())
    print("The rough molecular weight of insulin: " + str(molecularWeightInsulin))
    print("Percent error: " + str(((molecularWeightInsulin - molecularWeightInsulinActual)/molecularWeightInsulinActual)*100))
else:
    print("Error. Exiting program")
```

Saída esperada:

```
bInsulin: fvnqhlcgshlvealylvcgergffytpkt
aInsulin: giveqcctsicslyqlenycn
molecularWeightInsulinActual: 5807.63
The rough molecular weight of insulin: 6696.420000000001
Percent error: 15.30383306099047
```

### Teste do tratamento de erro

Trocar o nome do arquivo para `files/insuline.json` (com erro de digitação) e executar. A saída deve ser:

```
Could not read file
Error. Exiting program
```

Desfazer a alteração em seguida.

---

## Laboratório 15: Apresentar a administração de sistemas com Python

**Objetivo:** executar comandos do Linux a partir do Python. Nome sugerido do arquivo: `sys-admin.py`.

Estes comandos são do Linux, então este laboratório deve ser executado no ambiente do laboratório.

1. **`os.system()`:** recebe o comando como texto.

```python
import os
os.system("ls")
```

2. **`subprocess.run()`:** mais completo e recomendado. Recebe o comando e os argumentos em uma lista. Importar o módulo e trocar a última linha do arquivo a cada passo:

```python
import subprocess

subprocess.run(["ls"])
```

3. **Com um argumento** (`-l` pede a listagem longa):

```python
subprocess.run(["ls", "-l"])
```

4. **Com dois argumentos** (o último é o nome de um arquivo):

```python
subprocess.run(["ls", "-l", "README.md"])
```

5. **Informações do sistema** com `uname -a`:

```python
command = "uname"
commandArgument = "-a"
print(f'Gathering system information with command: {command} {commandArgument}')
subprocess.run([command, commandArgument])
```

6. **Processos ativos** com `ps -x`:

```python
command = "ps"
commandArgument = "-x"
print(f'Gathering active process information with command: {command} {commandArgument}')
subprocess.run([command, commandArgument])
```

Cada passo mostra no terminal a mesma saída que o comando teria se fosse digitado direto no Bash. O conteúdo do diretório e dos processos vai variar de ambiente para ambiente.

---

## Laboratório 16: Usar o depurador

**Objetivo:** percorrer um programa passo a passo com o depurador do VS Code. Nome sugerido do arquivo: `debugger.py`.

1. Colar o código no arquivo:

```python
name = "John"
print("Hello " + name + ".")
age = 40
print(name + " is " + str(age) + " years old.")
```

2. Abrir o depurador com o ícone **Run and Debug** na barra lateral esquerda.
3. Clicar na margem à esquerda das linhas 1 e 4 para criar dois pontos de interrupção (aparece um ponto vermelho em cada).
4. Na seção **WATCH**, escolher o ícone **+** e adicionar as expressões `name` e `age`.
5. Escolher **Run and Debug** e, se pedir, selecionar **Python Debugger** e **Python file**. O programa para na linha 1.
6. Usar **Step Over** na barra do depurador. A linha 1 é executada e o valor de `name` aparece em **VARIABLES**.
7. Usar **Continue**. O programa para na linha 4 e o valor de `age` aparece.
8. Usar **Continue** de novo para terminar o programa.

Exercício 2: repetir o processo nos programas dos laboratórios anteriores para praticar.

---

## Laboratório 17: Depurar o programa de cifra de César

**Objetivo:** usar o depurador para achar e corrigir o erro em quatro versões do programa do laboratório 13. Nomes sugeridos: `debug-caesar-1.py` a `debug-caesar-4.py`.

Em cada exercício, criar o arquivo, colar o código com defeito do laboratório, executar, observar o sintoma, achar a causa com o depurador (pontos de interrupção, **Step Over** e **WATCH**) e corrigir. A tabela resume o que procurar:

| Versão | Sintoma | Causa | Correção |
|---|---|---|---|
| 1 | `TypeError: unsupported operand type(s) for +: 'int' and 'str'` na função `encryptMessage` | A chave vem de `input()` como texto e é somada direto a um número: `position + cipherKey` | Converter a chave: `position + int(cipherKey)` |
| 2 | A mensagem sai criptografada só em parte (`CYU Testart rocks!`) | A mensagem não é convertida para maiúsculas, e as letras minúsculas não existem no alfabeto: `uppercaseMessage = message` | `uppercaseMessage = message.upper()` |
| 3 | A criptografia está certa, mas a descriptografia sai errada (`EAW VIWXEVX VSGOW!`) | `decryptMessage` calcula a chave negativa, mas passa `cipherKey` em vez de `decryptKey` | `return encryptMessage(message, decryptKey, alphabet)` |
| 4 | A mensagem "descriptografada" é igual à criptografada | O último `print` mostra `myEncryptedMessage` em vez de `myDecryptedMessage` | `print(f'Decrypted Message: {myDecryptedMessage}')` |

Depois de cada correção, executar com mensagens e chaves diferentes para validar. Saída correta (mensagem `AWS Restart rocks!`, chave `2`):

```
Encrypted Message: CYU TGUVCTV TQEMU!
Decrypted Message: AWS RESTART ROCKS!
```

A mensagem volta em maiúsculas porque o programa converte tudo com `.upper()` antes de criptografar.
