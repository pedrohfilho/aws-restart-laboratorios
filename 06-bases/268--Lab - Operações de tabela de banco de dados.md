# Operações de tabela de banco de dados (CREATE, SHOW, ALTER, DROP)

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Praticar as operações básicas de SQL sobre bancos e tabelas: criar, listar, alterar e apagar. O ambiente já tem um servidor MySQL e uma instância EC2 chamada `Command Host` com o cliente `mysql`. Os dados de exemplo vêm de estatísticas públicas da Finlândia. Duração prevista: cerca de 45 minutos.

## Comandos usados

| Comando | Para que serve |
|---|---|
| `SHOW DATABASES;` | Lista os bancos existentes |
| `CREATE DATABASE world;` | Cria o banco `world` |
| `CREATE TABLE world.country (...)` | Cria a tabela com colunas, tipos e chave primária (`Code`) |
| `USE world;` e `SHOW TABLES;` | Escolhe o banco e lista as tabelas |
| `SHOW COLUMNS FROM world.country;` | Lista as colunas e propriedades |
| `ALTER TABLE ... RENAME COLUMN` | Corrige o nome de uma coluna |
| `DROP TABLE` e `DROP DATABASE` | Apaga tabela e banco (sem volta, sem backup) |

## Passo a passo previsto

**Tarefa 1: conectar ao Command Host**
1. No console: **EC2 > Instances**, marcar `Command Host`, **Connect > Session Manager > Connect**.
2. Rodar `sudo su` e `cd /home/ec2-user/`.
3. Conectar ao banco com `mysql -u root --password='<senha fornecida no laboratório>'`.

**Tarefa 2: criar banco e tabela**
1. `SHOW DATABASES;`, depois `CREATE DATABASE world;` e `SHOW DATABASES;` de novo para confirmar.
2. Criar a tabela `country` com as colunas do enunciado (código, nome, continente como `enum`, região, área, população, expectativa de vida, PNB, chefe de estado etc.), com `PRIMARY KEY (Code)`.
3. `USE world;`, `SHOW TABLES;` e `SHOW COLUMNS FROM world.country;`.
4. O enunciado traz de propósito um erro de digitação (`Conitinent`). Corrigir com `ALTER TABLE world.country RENAME COLUMN Conitinent TO Continent;` e conferir com `SHOW COLUMNS`.
5. **Desafio 1:** criar a tabela `city` com duas colunas `Name` e `Region`, ambas `CHAR`. Resposta prevista: `CREATE TABLE world.city (Name CHAR(35), Region CHAR(26));`.

**Tarefa 3: apagar**
1. `DROP TABLE world.city;`.
2. **Desafio 2:** `DROP TABLE world.country;`.
3. `SHOW TABLES;` deve vir vazio.
4. `DROP DATABASE world;` e `SHOW DATABASES;` para confirmar.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **`Command Host` não aparece.** O laboratório ainda está sendo preparado ou a região está errada; aguardar alguns minutos.
- **Botão Connect indisponível.** Esperar e tentar de novo.
- **Sessão sem resposta.** Fechar, reconectar e repetir `sudo su`, `cd` e o login no `mysql`.
- **Colar no Session Manager.** `Ctrl+Shift+V` no Windows.
- **Aspas na senha.** Usar aspas simples ao redor da senha por causa dos caracteres especiais.
- **Esquecer `USE world;`.** Sem ele, comandos sem o prefixo `world.` falham.
- **Digitar `Continent` direto na criação.** O lab quer o erro para praticar o `ALTER`; seguir o enunciado.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Um banco relacional organiza dados em tabelas com esquema bem definido e chave primária.
- `CREATE`, `SHOW`, `ALTER` e `DROP` formam o ciclo básico de definição de dados (DDL).
- `DROP` é definitivo: sem backup, não há recuperação.
- Dá para corrigir o esquema depois com `ALTER TABLE`.
