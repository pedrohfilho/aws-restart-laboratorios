# Criar um servidor de banco de dados (Amazon RDS) e usá-lo por uma aplicação web

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Reforçar o uso de um banco relacional gerenciado: lançar uma instância Amazon RDS para MySQL com alta disponibilidade (Multi-AZ), liberar a conexão a partir do servidor web e usar uma aplicação web (agenda de contatos) que grava no banco. O ambiente já traz a `Lab VPC`, o servidor web e o grupo de segurança `Web Security Group`. Duração prevista: cerca de 45 minutos.

## Serviços e conceitos

| O que | Para que serve |
|---|---|
| Grupo de segurança `DB Security Group` | Só deixa entrar a porta 3306 vinda do `Web Security Group` |
| Grupo de sub-redes do RDS | Diz em quais sub-redes (de pelo menos duas zonas) o banco pode ficar |
| Amazon RDS for MySQL, Multi-AZ | Banco gerenciado com cópia síncrona em outra zona de disponibilidade |
| Endpoint | Endereço usado pela aplicação para falar com o banco |
| Aplicação web "Address Book" | Prova que os dados são gravados no RDS |

## Passo a passo previsto

**Tarefa 1: grupo de segurança do banco**
1. **VPC > Security groups > Create security group**: nome `DB Security Group`, VPC `Lab VPC`.
2. Regra de entrada: tipo **MySQL/Aurora (3306)**, origem personalizada, escolhendo o `Web Security Group` (digitar `sg` para buscar).
3. **Create security group**.

**Tarefa 2: grupo de sub-redes**
1. **RDS > Subnet groups > Create DB Subnet Group**: nome e descrição `DB Subnet Group`, VPC `Lab VPC`.
2. Primeira e segunda zonas de disponibilidade; sub-redes privadas `10.0.1.0/24` e `10.0.3.0/24`.
3. **Create**.

**Tarefa 3: criar a instância RDS**
1. **Databases > Create database > Full configuration**.
2. Engine **MySQL**, modelo **Dev/Test**, **Multi-AZ DB instance deployment (2 instances)**, versão padrão.
3. Identificador `lab-db`, usuário mestre `main`, credencial **Self managed** com a senha indicada no laboratório (desmarcar a geração automática).
4. Classe **Burstable** `db.t3.medium`; armazenamento **gp3** de 20 GiB.
5. Conectividade: sem recurso EC2 conectado; **Lab VPC**; **DB Subnet Group**; acesso público **No**; remover o grupo `default` e escolher `DB Security Group`.
6. Desmarcar o monitoramento avançado e o Performance Insights; em **Additional configuration**, nome inicial do banco `lab`; desmarcar os backups automáticos (só para o lab ficar rápido; em produção deve ficar ligado).
7. **Create database**, abrir `lab-db` e esperar cerca de 4 minutos (status **Modifying** ou **Available**). Copiar o **Endpoint** para um editor de texto.

**Tarefa 4: usar a aplicação**
1. No Vocareum, **AWS Details**, copiar o IP do `WebServer` e abrir em outra aba.
2. Na página, clicar no link **RDS**.
3. Informar o endpoint, o banco `lab`, o usuário `main` e a senha, e **Submit**.
4. Depois de alguns segundos aparece a agenda; adicionar, editar e remover contatos.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Origem da regra no grupo de segurança.** Precisa ser o `Web Security Group`, não um IP; senão a aplicação não conecta.
- **Escolher as sub-redes erradas.** Só as privadas `10.0.1.0/24` e `10.0.3.0/24`.
- **Esquecer de remover o grupo `default`** e de selecionar o `DB Security Group`.
- **Nome inicial do banco.** Tem de ser `lab`, o mesmo informado na aplicação.
- **Conectar cedo demais.** Esperar o banco sair de "Creating" (cerca de 4 minutos).
- **Endpoint copiado com texto extra.** Usar só o nome do host.
- **Pop-up "Suggested add-ons".** Fechar.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- RDS entrega banco gerenciado, com backup, patches e alta disponibilidade.
- Multi-AZ mantém uma cópia síncrona em outra zona para failover automático.
- O banco fica em sub-redes privadas e só aceita tráfego do grupo de segurança do servidor web (defesa em camadas).
- Uma aplicação se liga ao banco pelo endpoint, com usuário e senha.
