# Introdução ao Amazon Aurora: criar o banco, conectar e consultar

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Criar um cluster Amazon Aurora (compatível com MySQL) pelo Amazon RDS, conectar a ele a partir da instância `Command Host`, criar uma tabela, inserir registros e consultar. O ambiente já traz a `LabVPC`, o grupo de sub-redes `dbsubnetgroup`, o grupo de segurança `DBSecurityGroup` e a instância EC2. Pré-requisitos: noções de Linux e de SQL. Duração prevista: cerca de 40 minutos.

## Serviços e comandos

| O que | Para que serve |
|---|---|
| Amazon RDS / Amazon Aurora | Banco relacional gerenciado; Aurora é compatível com MySQL e mais rápido |
| Modelo Dev/Test, `db.t3.medium` | Configuração barata para laboratório |
| Grupo de sub-redes e grupo de segurança | Definem onde o banco fica e quem pode acessá-lo |
| Endpoint do cluster (writer) | Endereço para gravar e consultar; faz failover automático |
| Endpoint de leitura (reader) | Distribui consultas entre réplicas |
| `sudo yum install mariadb -y` | Instala o cliente `mysql` na instância |
| `mysql -u admin -h <endpoint>` | Conecta ao Aurora |

## Passo a passo previsto

**Tarefa 1: criar o Aurora**
1. **RDS > Databases > Create database > Standard create**, engine **Aurora (MySQL Compatible)**, versão padrão da série 8.0, modelo **Dev/Test**.
2. Identificador do cluster `aurora`, usuário mestre `admin` e a senha indicada no laboratório.
3. Classe **Burstable** `db.t3.medium`; **Don't create an Aurora Replica** (sem Multi-AZ).
4. Conectividade: VPC **LabVPC**, grupo de sub-redes **dbsubnetgroup**, acesso público **No**, trocar o grupo de segurança `default` por **DBSecurityGroup**.
5. Desmarcar o monitoramento avançado, abrir **Additional configuration** e dar o nome inicial de banco `world`; desmarcar criptografia e a atualização automática de versão menor.
6. **Create database**. Leva cerca de 5 minutos; pode seguir para a próxima tarefa. Fechar o pop-up de add-ons, se aparecer.

**Tarefa 2: conectar ao Command Host**
1. **EC2 > Instances**, marcar `Command Host`, **Connect > Session Manager > Connect**.

**Tarefa 3: configurar a conexão**
1. `sudo yum install mariadb -y` (cliente).
2. Em RDS > Databases, esperar `aurora-instance-1` ficar **Available**, abrir `aurora`, aba **Connectivity & security** e copiar o **Endpoint do Writer**.
3. No terminal: `mysql -u admin --password='<senha>' -h <endpoint>`. O prompt vira `MySQL [(none)]>`.

**Tarefa 4: criar tabela, inserir e consultar**
1. `SHOW DATABASES;` (deve listar o banco `world`) e `USE world;`.
2. Criar a tabela `country` com as colunas do enunciado.
3. Inserir cinco países (Gabão, Irlanda, Tailândia, Costa Rica e Austrália).
4. `SELECT * FROM country WHERE GNP > 35000 AND Population > 10000000;`. Esperado: Austrália e Tailândia (2 linhas).

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Conectar antes de o banco ficar `Available`.** Esperar o status.
- **Esquecer de trocar o grupo de segurança.** Sem o `DBSecurityGroup`, a instância não alcança o banco.
- **Copiar o endpoint errado.** Usar o do cluster (writer), não o ARN nem o nome da instância.
- **Placeholders.** Trocar `<endpoint>` sem manter `<` e `>`.
- **Esquecer o nome inicial do banco (`world`).** Sem ele, `USE world;` falha.
- **Aviso de 7 warnings ao criar a tabela.** Esperado (tipos com largura de exibição).
- **Colar no Session Manager.** `Ctrl+Shift+V` no Windows.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- O Aurora é um banco relacional gerenciado e compatível com MySQL, com failover automático.
- O endpoint do cluster serve para gravação e o de leitura distribui consultas entre réplicas.
- Banco em sub-rede privada, sem acesso público, só é acessado de dentro da VPC (por exemplo, por uma instância EC2 com cliente).
- Grupos de segurança controlam quem fala com o banco.
