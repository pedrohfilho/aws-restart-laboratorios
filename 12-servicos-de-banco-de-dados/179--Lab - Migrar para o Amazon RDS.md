# Migrar o banco do site Café para o Amazon RDS (MariaDB)

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Mover o banco de dados do site Café, que roda dentro da própria instância EC2 (pilha LAMP), para uma instância **Amazon RDS MariaDB** gerenciada, e reconfigurar a aplicação para usá-la. Tudo é montado pela AWS CLI: grupo de segurança, duas sub-redes privadas, grupo de sub-redes e a instância RDS. A migração usa `mysqldump` e `mysql`. No fim, monitora-se o RDS pelo CloudWatch. O ambiente traz a `Cafe VPC` (`10.200.0.0/20`), a `CafeInstance`, a `CLI Host` e a aplicação, que guarda os dados de conexão no Parameter Store. Duração prevista: cerca de 60 minutos.

## Arquitetura

- **Antes:** a `CafeInstance` (`t3.small`, sub-rede pública) tem aplicação e banco juntos.
- **Depois:** a aplicação continua na `CafeInstance`; o banco vai para o RDS em sub-redes privadas da mesma VPC, protegido por um grupo de segurança que só aceita a porta 3306 vinda do grupo de segurança da aplicação.

## Serviços e comandos

| O que | Para que serve |
|---|---|
| `aws ec2 create-security-group` / `authorize-security-group-ingress` | Cria `CafeDatabaseSG` e libera a porta 3306 só para o `CafeSecurityGroup` |
| `aws ec2 create-subnet` | Cria duas sub-redes privadas (CIDR sem sobreposição; exemplos do lab: `10.200.2.0/23` na zona da instância e `10.200.10.0/23` em outra zona) |
| `aws rds create-db-subnet-group` | Grupo `CafeDB Subnet Group` com as duas sub-redes |
| `aws rds create-db-instance` | Cria `CafeDBInstance` (MariaDB, `db.t3.micro`, 20 GB, sem acesso público) |
| `aws rds describe-db-instances --query ...` | Acompanha o status até `available` e obtém o endpoint |
| `mysqldump ... > cafedb-backup.sql` | Backup do banco local |
| `mysql ... --host=<endpoint> < cafedb-backup.sql` | Restaura no RDS |
| Parameter Store `/cafe/dbUrl` | Aponta a aplicação para o novo banco |
| CloudWatch (aba Monitoring do RDS) | `CPUUtilization`, `DatabaseConnections`, `FreeStorageSpace` etc. |

## Passo a passo previsto

**Tarefa 1: gerar dados**
1. No Vocareum, **Details > Show** e copiar `CafeInstanceURL` e os demais valores (VPC, grupo de segurança, zona) para um editor.
2. No site, **Menu**: pedir ao menos um de cada item e **Submit Order**.
3. Abrir **Order History** e anotar quantos pedidos existem (será comparado depois).

**Tarefa 2: criar o RDS pela CLI**
1. **EC2 > Instances > CLI Host > Connect > EC2 Instance Connect**; rodar `aws configure` com a chave, o segredo e a região `LabRegion` (formato `json`).
2. Criar o grupo de segurança `CafeDatabaseSG` na VPC do café; guardar o `GroupId`.
3. Adicionar a regra de entrada TCP 3306 com origem no grupo `CafeSecurityGroup`; conferir com `describe-security-groups`.
4. Criar a sub-rede privada 1 (mesma zona da `CafeInstance`) e a 2 (outra zona); guardar os `SubnetId`.
5. Criar `CafeDB Subnet Group` com as duas sub-redes.
6. `aws rds create-db-instance` com os parâmetros do laboratório (identificador `CafeDBInstance`, engine `mariadb` 10.5.13, `db.t3.micro`, 20 GB, mesma zona da instância, o grupo de sub-redes e o `CafeDatabaseSG`, `--no-publicly-accessible`, usuário `root` e a senha indicada no laboratório).
7. Repetir `describe-db-instances` até o status ser `available` (até 10 minutos; passa por `creating`, `modifying`, `backing-up`) e anotar o **endpoint**.

**Tarefa 3: migrar os dados**
1. Conectar na `CafeInstance` por EC2 Instance Connect.
2. `mysqldump --user=root --password=... --databases cafe_db --add-drop-database > cafedb-backup.sql`; opcionalmente ver o arquivo com `less`.
3. Restaurar: `mysql --user=root --password=... --host=<endpoint> < cafedb-backup.sql`.
4. Verificar: entrar no `cafe_db` do RDS e rodar `select * from product;`; sair com `exit`.

**Tarefa 4: apontar o site para o RDS**
1. **Systems Manager > Parameter Store > /cafe/dbUrl > Edit:** colocar o endpoint do RDS e salvar.
2. Recarregar o site e abrir **Order History**: o número de pedidos deve ser igual ao anotado antes. Opcional: fazer novos pedidos.

**Tarefa 5: monitorar**
1. **RDS > Databases > cafedbinstance > Monitoring:** ver as métricas (`CPUUtilization`, `DatabaseConnections`, `FreeStorageSpace`, `FreeableMemory`, `WriteIOPS`, `ReadIOPS`).
2. Na `CafeInstance`, abrir uma sessão `mysql` no RDS e rodar uma consulta; o gráfico `DatabaseConnections` mostra 1 conexão (esperar 1 minuto e atualizar).
3. Sair com `exit`; depois de 1 minuto o gráfico volta a 0.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Placeholders** (`<CafeInstance VPC ID>`, `<CafeDatabaseSG Group ID>`, `<RDS Instance Database Endpoint Address>`...): trocar todos, sem `< >`.
- **CIDR sobreposto.** As sub-redes novas precisam estar dentro da VPC e sem sobrepor as existentes.
- **Zona da segunda sub-rede.** Precisa ser diferente da zona da `CafeInstance` (o lab cita que não pode terminar em `a`).
- **Aspas na senha** (`'...'`) por causa dos caracteres especiais.
- **Instância ainda `creating`.** Esperar o status `available` antes de migrar.
- **Regra de entrada 3306 com origem errada.** Precisa ser o grupo de segurança da aplicação, não um IP.
- **Contagem de pedidos diferente.** Conferir se o parâmetro `/cafe/dbUrl` foi salvo e se a restauração rodou sem erro.
- **Não publicar** senhas, chaves ou endpoints reais.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Como tirar o banco do servidor da aplicação e usar um banco gerenciado (backups, patches, monitoramento).
- Banco em sub-rede privada, acessível só pelo grupo de segurança da aplicação (defesa em camadas).
- Migração simples com `mysqldump` e `mysql`.
- Boas práticas de aplicação: configuração externalizada no Parameter Store permite trocar o banco sem alterar o código.
- Métricas do RDS pelo CloudWatch.
