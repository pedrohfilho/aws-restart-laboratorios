# Desafio de scripts em Bash (criar arquivos numerados em lotes)

## Objetivo e ambiente

Sem passo a passo: escrever um script que cria 25 arquivos vazios por execução, com o nome seguido de um número, sempre continuando do maior número que já existe, sem digitar os números no código. Instância Amazon Linux por SSH. Duração prevista: cerca de 55 minutos.

## Solução

```bash
#!/bin/bash
nome="pedro"
maior=0

for arquivo in "$nome"*; do
    numero=${arquivo#"$nome"}
    if [[ $numero =~ ^[0-9]+$ ]] && (( numero > maior )); then
        maior=$numero
    fi
done

for (( i = maior + 1; i <= maior + 25; i++ )); do
    touch "$nome$i"
done

ls -l "$nome"*
```

## Como funciona

1. O primeiro laço olha os arquivos que começam com o nome e retira o prefixo para sobrar o número.
2. A expressão `^[0-9]+$` ignora o que não for número, inclusive quando ainda não existe nenhum arquivo.
3. O maior número encontrado vira o ponto de partida.
4. O segundo laço cria os próximos 25 com `touch`.

## Como testar

1. `chmod +x lote.sh` e `./lote.sh`: cria de 1 a 25.
2. Executar de novo: cria de 26 a 50.
3. Conferir com `ls -l`.

## Pontos de atenção

- Procurar o maior número é melhor que contar arquivos: se algum for apagado, a contagem repetiria nomes.
- O script trabalha na pasta de onde é executado.

## O que aprendi

- Dá para resolver o problema só com recursos do próprio Bash: laços, condição e manipulação de texto em variável.
- Testar duas execuções seguidas prova que o script continua de onde parou.
