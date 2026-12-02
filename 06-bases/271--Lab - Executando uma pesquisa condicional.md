# Pesquisa condicional: WHERE, BETWEEN, LIKE, SUM e LOWER

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Filtrar registros da tabela `country` (banco `world`) com cláusulas e funções: `WHERE`, `BETWEEN`, `LIKE` com curinga, apelido de coluna com `AS`, `SUM()` e `LOWER()`. Mesmo ambiente dos anteriores (`Command Host` com cliente MySQL). Duração prevista: cerca de 45 minutos.

## Comandos usados

| Comando | Para que serve |
|---|---|
| `WHERE Population >= ... AND Population <= ...` | Faixa de valores com duas condições |
| `WHERE Population BETWEEN a AND b` | Mesma faixa, mais legível (limites incluídos) |
| `WHERE Region LIKE "%Europe%"` | Busca por padrão de texto; `%` é o curinga |
| `SELECT sum(Population)` | Soma de uma coluna |
| `AS "Europe Population Total"` | Apelido da coluna no resultado |
| `LOWER(Region) LIKE "%central%"` | Compara tudo em minúsculas, para ignorar diferença de caixa |

## Passo a passo previsto

**Tarefa 1: conectar:** igual aos anteriores (EC2 > `Command Host` > Session Manager, `sudo su`, `cd /home/ec2-user/`, login no `mysql` com a senha do laboratório).

**Tarefa 2: consultar o banco `world`**
1. `SHOW DATABASES;` e `SELECT * FROM world.country;` para rever o esquema.
2. Filtrar população entre 50 e 100 milhões com `>=`, `AND` e `<=`.
3. Repetir com `BETWEEN 50000000 AND 100000000` e comparar: o resultado é o mesmo.
4. Somar a população dos países cuja região contém `Europe` com `LIKE "%Europe%"` e `sum()`.
5. Repetir a soma com o apelido `Europe Population Total` para a coluna ficar legível.
6. Ver a diferença de caixa: o SQL não diferencia `SELECT` de `select`, mas o banco pode ser sensível à caixa em textos; usar `LOWER(Region) LIKE "%central%"` para evitar surpresas.

**Desafio:** somar a área e a população da América do Norte. Resposta prevista (a validar): `SELECT SUM(SurfaceArea), SUM(Population) FROM world.country WHERE Region = 'North America';`.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Esquecer os `%` no `LIKE`.** Sem o curinga, só acha texto idêntico.
- **`BETWEEN` inclui os limites.** Não é "estritamente entre".
- **Nome da coluna em outra caixa** (`population` x `Population`). Aqui funciona, mas é melhor seguir o nome do banco.
- **Região exata no desafio.** Conferir como o banco escreve `North America` antes de filtrar.
- **Aspas duplas ou simples.** O MySQL aceita as duas para texto; manter consistência.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- `BETWEEN` simplifica filtros de faixa.
- `LIKE` com `%` permite busca parcial por texto.
- Funções como `SUM()` e `LOWER()` entram tanto no `SELECT` quanto no `WHERE`.
- Aliases deixam o resultado mais claro para quem lê.
