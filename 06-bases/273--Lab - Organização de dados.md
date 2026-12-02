# Organização de dados: GROUP BY, OVER e RANK

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Agrupar registros para análise usando `GROUP BY` com `SUM()` e funções de janela com `OVER()`, incluindo `RANK()`. Banco `world` (tabelas `city`, `country` e `countrylanguage`) e instância `Command Host` com cliente MySQL, como nos anteriores. Duração prevista: cerca de 45 minutos.

## Comandos usados

| Comando | Para que serve |
|---|---|
| `ORDER BY Population DESC` | Ordena do maior para o menor |
| `GROUP BY Region` + `SUM(Population)` | Um resultado por região, com a população somada |
| `SUM(...) OVER (PARTITION BY Region ORDER BY Population)` | Total acumulado dentro de cada região, sem colapsar as linhas |
| `RANK() OVER (PARTITION BY ... ORDER BY ...)` | Posição de cada linha dentro do grupo |

## Passo a passo previsto

**Tarefa 1: conectar:** igual aos anteriores (EC2 > `Command Host` > Session Manager, `sudo su`, `cd /home/ec2-user/`, login no `mysql` com a senha do laboratório).

**Tarefa 2: consultar o banco `world`**
1. `SHOW DATABASES;` e `SELECT * FROM world.country;`.
2. Listar os países da região `Australia and New Zealand` ordenados por população decrescente.
3. Agrupar: `SELECT Region, SUM(Population) ... WHERE Region = 'Australia and New Zealand' GROUP BY Region ORDER BY SUM(Population) DESC;`. Resultado: uma linha com o total da região.
4. Janela com total acumulado: `SUM(Population) OVER (PARTITION BY Region ORDER BY Population) AS 'Running Total'`. Cada país aparece junto do acumulado da região.
5. Acrescentar `RANK() OVER (PARTITION BY region ORDER BY population) AS 'Ranked'` para ver a posição de cada país.

**Desafio:** classificar os países de cada região por população, do maior para o menor. Resposta prevista (a validar): `SELECT Region, Name, Population, RANK() OVER (PARTITION BY Region ORDER BY Population DESC) AS Ranked FROM world.country;`. Aqui não se usa `GROUP BY`, porque queremos manter cada país em uma linha.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **`GROUP BY` x `OVER`.** `GROUP BY` reduz várias linhas a uma por grupo; `OVER` calcula por grupo mas mantém todas as linhas.
- **Ordem dentro do `OVER`.** `ORDER BY` dentro dele define o acumulado e a classificação; para o desafio, precisa ser `DESC`.
- **Aspas no apelido.** Aqui o laboratório usa aspas simples em `'Running Total'`.
- **Funções de janela exigem MySQL 8.** Se der erro de sintaxe, a versão pode ser mais antiga.
- **Empates no `RANK()`.** Empates recebem a mesma posição e pulam a seguinte.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- `GROUP BY` resume dados por categoria.
- Funções de janela (`OVER`) analisam dentro de grupos sem perder o detalhe das linhas.
- `RANK()` cria rankings por grupo, útil em relatórios.
- Escolher a ferramenta certa depende de querer o resumo ou o detalhe com contexto.
