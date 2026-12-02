# Desafio: criar e acessar um servidor RDS (tabelas, inserts e JOIN)

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Laboratório de desafio, com poucas instruções passo a passo: criar sozinho uma instância RDS, conectar a ela por SSH a partir da instância `LinuxServer`, criar duas tabelas, inserir dados e fazer um `INNER JOIN`. **A entrega é feita com capturas de tela** de cada etapa. Duração prevista: cerca de 45 minutos.

## Restrições do laboratório (resumo)

| Item | O que o ambiente exige |
|---|---|
| Engine | Aurora provisionado ou MySQL (Aurora Serverless não está disponível) |
| Modelo | Dev/Test ou Free tier |
| Disponibilidade | Sem instância em espera (sem Multi-AZ) |
| Classe | Burstable `db.t*`, de `micro` a `medium` |
| Armazenamento | gp2 até 100 GB; sem IOPS provisionado |
| Rede | `Lab VPC` e um grupo de segurança que deixe o `LinuxServer` conectar |
| Monitoramento | Desativar o Enhanced Monitoring (MySQL) |
| Compra | Somente On-Demand |

## Passo a passo previsto

1. **Criar o banco.** No RDS, **Create database**, engine MySQL (mais simples), modelo Dev/Test ou Free tier, sem Multi-AZ, `db.t3.micro` ou `db.t3.small`, gp2, `Lab VPC`. Anotar usuário, senha e nome do banco. No grupo de segurança, liberar a porta **3306** com origem no grupo de segurança do `LinuxServer`. Desabilitar o Enhanced Monitoring.
2. **Chave de acesso.** No Vocareum, **Details > Show** e baixar o arquivo `.pem` (Linux/macOS) ou `.ppk` (Windows). Anotar o endereço do `LinuxServer`.
3. **Conectar por SSH ao `LinuxServer`.** Linux/macOS: `chmod 400 chave.pem` e `ssh -i chave.pem ec2-user@<endereço>`. Windows: PuTTY com o `.ppk`.
4. **Instalar o cliente MySQL** (por exemplo, `sudo yum install mariadb -y`) e conectar: `mysql -u <usuario> -p -h <endpoint>`.
5. **Tabela `RESTART`:** `Student ID` (número), `Student Name`, `Restart City` e `Graduation Date` (data e hora). Exemplo de nomes sem espaço: `student_id INT, student_name VARCHAR(100), restart_city VARCHAR(100), graduation_date DATETIME`. 📸 captura.
6. **Inserir 10 linhas** em `RESTART`. 📸 captura.
7. **`SELECT * FROM RESTART;`** 📸 captura.
8. **Tabela `CLOUD_PRACTITIONER`:** `Student ID` (número) e `Certification Date` (data e hora). 📸 captura.
9. **Inserir 5 linhas** (usar IDs que existam em `RESTART`). 📸 captura.
10. **`SELECT * FROM CLOUD_PRACTITIONER;`** 📸 captura.
11. **JOIN:** `SELECT r.student_id, r.student_name, c.certification_date FROM RESTART r INNER JOIN CLOUD_PRACTITIONER c ON r.student_id = c.student_id;` 📸 captura.
12. **End Lab** e confirmar.

## Dificuldades prováveis

- **Sem conexão ao banco.** Quase sempre é a regra de entrada 3306 do grupo de segurança (origem errada) ou o banco em outra VPC.
- **Banco criado com opção bloqueada** (Multi-AZ, classe grande, IOPS provisionado): o ambiente recusa. Seguir a tabela de restrições.
- **Nome da coluna com espaço.** Usar `_` ou crases (`` `Student ID` ``).
- **Permissão do `.pem`.** Precisa de `chmod 400`, senão o SSH recusa a chave.
- **Esperar o banco ficar `Available`** antes de conectar.
- **IDs do JOIN.** Os `Student ID` da segunda tabela devem existir na primeira, senão o JOIN volta vazio.
- **Capturas.** Tirar todas na hora; são a prova de entrega.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Montar um RDS por conta própria, respeitando limites, sem roteiro passo a passo.
- Ligar o servidor ao banco por grupos de segurança.
- Criar tabelas, inserir e consultar dados, e juntar duas tabelas com `INNER JOIN`.
- Documentar o trabalho com capturas como evidência.
