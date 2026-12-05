# Trabalhando com funções SQL (agregação, texto e DISTINCT)

## Objetivo e ambiente

Usar funções do MySQL em consultas sobre a tabela `country` do banco `world`: funções de agregação (`SUM`, `AVG`, `MAX`, `MIN`, `COUNT`), de texto (`SUBSTRING_INDEX`, `LENGTH`, `TRIM`) e `DISTINCT` para remover duplicados. Mesmo ambiente (`Command Host` com cliente MySQL). Duração prevista: cerca de 45 minutos.

## Comandos usados

| Função | O que faz |
|---|---|
| `SUM()`, `AVG()` | Soma e média de uma coluna |
| `MAX()`, `MIN()` | Maior e menor valor |
| `COUNT()` | Quantidade de linhas com valor |
| `SUBSTRING_INDEX(Region, " ", 1)` | Parte do texto antes do primeiro espaço |
| `TRIM()` e `LENGTH()` | Remove espaços das pontas e conta os caracteres |
| `DISTINCT` | Elimina linhas repetidas do resultado |

## Passo a passo

**Tarefa 1: conectar:** igual aos anteriores (EC2 > `Command Host` > Session Manager, `sudo su`, `cd /home/ec2-user/`, login no `mysql` com a senha do laboratório).

**Tarefa 2: consultar o banco `world`**
1. `SHOW DATABASES;` e `SELECT * FROM world.country;`.
2. Resumo geral: `SELECT sum(Population), avg(Population), max(Population), min(Population), count(Population) FROM world.country;`.
3. Quebrar texto: `SELECT Region, substring_index(Region, " ", 1) FROM world.country;` (a segunda coluna mostra a primeira palavra da região).
4. Usar a função no filtro: `... WHERE substring_index(Region, " ", 1) = "Southern";`.
5. Tamanho de texto: `SELECT Region FROM world.country WHERE LENGTH(TRIM(Region)) < 10;` (aparecem valores repetidos).
6. Remover repetidos: `SELECT DISTINCT(Region) ... WHERE LENGTH(TRIM(Region)) < 10;`.

**Desafio:** listar os registros da região `Micronesia/Caribbean` separando em duas colunas, `Region Name 1` e `Region Name 2`. Resposta: usar `substring_index(Region, "/", 1)` e `substring_index(Region, "/", -1)` com `AS`, filtrando por `Region = 'Micronesia/Caribbean'`.

**Fim:** **End Lab** e confirmar.

## Pontos de atenção

- **`SUBSTRING_INDEX` e o sinal do número.** `1` pega o que vem antes do primeiro separador; `-1` pega o que vem depois do último.
- **Aspas do separador.** O separador é uma string (`" "` ou `"/"`).
- **`DISTINCT` com parênteses.** Funciona, mas é um comando, não uma função; o resultado é o mesmo.
- **Apelidos com espaço.** Usar aspas duplas (`AS "Region Name 1"`).
- **Valores nulos.** `AVG` e `COUNT` ignoram nulos; considerar isso ao ler os números.

## O que aprendi

- Funções de agregação resumem muitas linhas em um valor.
- Funções de texto ajudam a limpar, medir e dividir dados.
- Funções podem aparecer tanto no `SELECT` quanto no `WHERE`.
- `DISTINCT` remove duplicados, útil em listas de categorias.
