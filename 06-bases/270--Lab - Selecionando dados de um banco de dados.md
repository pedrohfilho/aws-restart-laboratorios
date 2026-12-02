# Selecionando dados com SELECT, COUNT, WHERE e ORDER BY

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Consultar o banco `world` (tabelas `city`, `country` e `countrylanguage`) com `SELECT`, a função `COUNT()` e os operadores `<`, `>`, `=`, `WHERE`, `ORDER BY` e `AND`. Mesmo ambiente dos laboratórios anteriores: `Command Host` com cliente MySQL. Duração prevista: cerca de 45 minutos.

## Comandos usados

| Comando | Para que serve |
|---|---|
| `SELECT * FROM world.country;` | Todas as colunas e linhas |
| `SELECT COUNT(*) FROM world.country;` | Conta as linhas da tabela |
| `SELECT Name, Capital, ... FROM ...` | Escolhe colunas específicas |
| `AS "Surface Area"` | Dá um apelido legível à coluna no resultado |
| `ORDER BY Population` / `DESC` | Ordena em ordem crescente ou decrescente |
| `WHERE Population > 50000000` | Filtra as linhas por condição |
| `AND` | Combina condições (as duas precisam ser verdadeiras) |

## Passo a passo previsto

**Tarefa 1: conectar** (igual aos anteriores): EC2 > `Command Host` > Session Manager, `sudo su`, `cd /home/ec2-user/` e `mysql` com a senha do laboratório.

**Tarefa 2: consultar o banco `world`**
1. `SHOW DATABASES;` e confirmar que `world` existe (se não existir, avisar o instrutor).
2. `SELECT * FROM world.country;`.
3. `SELECT COUNT(*) FROM world.country;` e `SHOW COLUMNS FROM world.country;` para ver o esquema.
4. Escolher colunas: `SELECT Name, Capital, Region, SurfaceArea, Population FROM world.country;`.
5. Renomear a coluna na saída com `AS "Surface Area"`.
6. Ordenar por `Population`, primeiro crescente, depois com `DESC`.
7. Filtrar com `WHERE Population > 50000000` mantendo a ordenação.
8. Combinar duas condições: população maior que 50.000.000 `AND` menor que 100.000.000.

**Desafio:** qual país do sul da Europa tem mais de 50 milhões de habitantes? Resposta prevista (a validar): `SELECT Name, Population FROM world.country WHERE Region = 'Southern Europe' AND Population > 50000000;`. Esperado: Itália, talvez também outros, conforme os dados.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Banco `world` ausente.** O ambiente ainda pode estar sendo preparado; esperar e conferir a região.
- **Esquecer o ponto e vírgula.** O MySQL fica esperando o resto do comando.
- **Aspas no `AS`.** Usar aspas duplas ao redor do apelido com espaço.
- **`ORDER BY` fica antes ou depois do `WHERE`?** O `WHERE` vem primeiro, depois o `ORDER BY`.
- **Saída longa na tela.** Rolar para o início para ver o cabeçalho.
- **Valor do filtro do desafio.** O texto da região precisa estar igual ao do banco (`Southern Europe`).

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- `SELECT` lê dados sem alterá-los; dá para escolher colunas, apelidos e ordem.
- `COUNT()` resume dados em um número.
- `WHERE` filtra; `AND` combina condições; `ORDER BY` ordena.
- Consultas bem escritas trazem só o que importa, em vez da tabela inteira.
