# Inserir, atualizar e excluir dados (INSERT, UPDATE, DELETE e importação de arquivo SQL)

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Validar a configuração do banco `world` (tabelas `city`, `country` e `countrylanguage`) executando `INSERT`, `UPDATE` e `DELETE` na tabela `country` e, no fim, importar os dados de um arquivo de backup SQL. Mesmo ambiente do laboratório anterior: servidor MySQL e instância EC2 `Command Host`. Duração prevista: cerca de 45 minutos.

## Comandos usados

| Comando | Para que serve |
|---|---|
| `SELECT * FROM world.country;` | Lê todas as colunas e linhas |
| `INSERT INTO world.country VALUES (...)` | Insere uma linha (valores na ordem das colunas) |
| `SELECT ... WHERE Code IN ('IRL','AUS')` | Confere só as linhas inseridas |
| `UPDATE world.country SET ...` | Altera colunas; sem `WHERE`, altera todas as linhas |
| `SET FOREIGN_KEY_CHECKS = 0;` | Desliga a checagem de chaves estrangeiras (necessário para apagar tudo) |
| `DELETE FROM world.country;` | Apaga linhas; sem `WHERE`, apaga todas |
| `mysql ... < world.sql` | Carrega um arquivo de script SQL no servidor |

## Passo a passo previsto

**Tarefa 1: conectar**
1. EC2 > `Command Host` > **Connect > Session Manager**.
2. `sudo su`, `cd /home/ec2-user/` e entrar no `mysql` com a senha fornecida no laboratório.
3. `SHOW DATABASES;` e anotar os bancos existentes.

**Tarefa 2: inserir**
1. `SELECT * FROM world.country;` para ver a tabela.
2. Inserir duas linhas, Irlanda (`IRL`) e Austrália (`AUS`), com valores na mesma ordem das colunas.
3. Conferir com `SELECT ... WHERE Code IN ('IRL','AUS');`. Devem aparecer as duas linhas.

**Tarefa 3: atualizar**
1. `UPDATE world.country SET Population = 0;` muda todas as linhas, porque não há `WHERE`. Conferir com `SELECT`.
2. `UPDATE world.country SET Population = 100, SurfaceArea = 100;` e conferir.

**Tarefa 4: excluir**
1. `SET FOREIGN_KEY_CHECKS = 0;` e `DELETE FROM world.country;`.
2. `SELECT * FROM world.country;` deve vir vazio.

**Tarefa 5: importar um arquivo SQL**
1. `QUIT;` para sair do MySQL.
2. Conferir que o arquivo existe: `ls /home/ec2-user/world.sql`.
3. Carregar: `mysql -u root --password=... < /home/ec2-user/world.sql`.
4. Entrar de novo, `USE world;` e `SHOW TABLES;` (devem aparecer `city`, `country` e `countrylanguage`).
5. `SELECT * FROM country;` agora mostra muito mais linhas; consultar também `city` e `countrylanguage`.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **`UPDATE` e `DELETE` sem `WHERE` atingem tudo.** É proposital no lab, mas é o erro mais perigoso na vida real.
- **Ordem dos valores no `INSERT`.** Tem de seguir a ordem das colunas da tabela; qualquer erro de contagem dá erro.
- **Aspas e acentos.** Textos como `Ireland/Éire` precisam estar entre aspas simples; conferir o colar no terminal.
- **Apagar com chave estrangeira.** Por isso o `SET FOREIGN_KEY_CHECKS = 0`.
- **Importação com a senha na linha de comando.** Usar aspas simples na senha e entrar no `mysql` de novo depois.
- **Sessão travada.** Reconectar e repetir `sudo su`, `cd` e login.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- `INSERT`, `UPDATE` e `DELETE` formam a manipulação de dados (DML); a ausência de `WHERE` afeta todas as linhas.
- Mudanças podem ser irreversíveis, então é preciso cuidado e backup.
- Arquivos `.sql` carregam muitos dados de uma vez, bem mais rápido que linha por linha.
- Chaves estrangeiras protegem a integridade entre tabelas.
