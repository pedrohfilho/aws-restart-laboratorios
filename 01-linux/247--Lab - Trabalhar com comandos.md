# Trabalhar com comandos (tee, sort, cut, sed e pipe)

## Objetivo e ambiente

Manipular texto pelo terminal e encadear comandos. Instância Linux por SSH. Duração prevista: cerca de 30 minutos.

## Comandos usados

| Comando | Para que serve |
|---|---|
| `hostname \| tee file1.txt` | Mostra na tela e grava no arquivo |
| `cat > test.csv` + `Ctrl+D` | Cria um arquivo digitando o conteúdo |
| `sort test.csv` | Ordena as linhas |
| `grep Paris test.csv` | Procura um texto |
| `cut -d ',' -f 1 cities.csv` | Pega o primeiro campo, separado por vírgula |
| `sed 's/,/./' arquivo` | Troca a primeira vírgula de cada linha por ponto |

## Passo a passo

1. Gravar o `hostname` com `tee` e conferir com `ls`.
2. Criar `test.csv` com a lista de fábricas e lojas, ordenar e procurar `Paris`.
3. Criar `cities.csv` com cidade e estado e extrair só as cidades com `cut`.
4. Desafio: usar `sed` para trocar a primeira vírgula por ponto nos dois arquivos.

## Pontos de atenção

- O roteiro usa `find | grep Paris test.csv`, mas o `grep` lê direto o arquivo e ignora o que vem do `find`; `grep Paris test.csv` basta.
- O `sed` só altera a saída na tela; para gravar usar `sed -i`.
- Sem o `g` no final, o `sed` troca só a primeira ocorrência de cada linha.

## O que aprendi

- Comandos pequenos combinados com `|` resolvem tarefas sem abrir um editor.
- `cut` separa colunas, `sort` organiza e `sed` substitui.
