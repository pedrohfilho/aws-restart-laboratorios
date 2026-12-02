# Criar instâncias do Amazon EC2 pelo console e pela AWS CLI (bastion host e servidor web)

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Lançar uma instância EC2 pelo console (um **bastion host**), conectar a ela com o EC2 Instance Connect e, de dentro dela, usar a AWS CLI para lançar uma segunda instância que será um servidor web. O ambiente já traz a `Lab VPC` com uma sub-rede pública, o grupo `WebSecurityGroup` (libera HTTP), o perfil `Bastion-Role` e uma instância `Misconfigured Web Server` para os desafios opcionais. Duração prevista: cerca de 45 minutos.

## Serviços e comandos

| O que | Para que serve |
|---|---|
| Console EC2 (Launch instance) | Lançar o bastion host |
| EC2 Instance Connect | Terminal no navegador, sem chave de par |
| Perfil IAM `Bastion-Role` | Dá à instância permissão para chamar o EC2 pela CLI |
| `aws ssm get-parameters` | Busca o ID da AMI Amazon Linux 2 mais recente no Parameter Store |
| `aws ec2 describe-subnets` / `describe-security-groups` | Descobre IDs da sub-rede pública e do grupo de segurança web |
| `wget` do `UserData.txt` | Baixa o script que instala o servidor web na criação |
| `aws ec2 run-instances` | Lança a instância pela CLI |
| `aws ec2 describe-instances --query ... --output text` | Acompanha o estado e obtém o DNS público |

## Passo a passo previsto

**Tarefa 1: lançar o bastion host (console)**
1. **EC2 > Launch instance**; nome `Bastion host`.
2. AMI **Amazon Linux 2** (padrão do Quick Start); tipo `t3.micro`.
3. Par de chaves: **Proceed without key pair**.
4. Rede: editar, VPC **Lab VPC**, sub-rede pública, IP público habilitado; grupo de segurança novo `Bastion security group`, descrição `Permit SSH connections`.
5. Armazenamento padrão (8 GiB). Em **Advanced details**, perfil IAM **Bastion-Role**.
6. **Launch instance > View all instances**.

**Tarefa 2: entrar no bastion**
1. Selecionar a instância, **Connect > EC2 Instance Connect > Connect**.

**Tarefa 3: lançar o servidor web pela CLI** (tudo no terminal do bastion)
1. **AMI:** descobrir a região pelos metadados, exportar `AWS_DEFAULT_REGION` e guardar o ID da AMI na variável `AMI` com `aws ssm get-parameters`.
2. **Sub-rede:** `SUBNET=$(aws ec2 describe-subnets --filters 'Name=tag:Name,Values=Public Subnet' ...)`.
3. **Grupo de segurança:** `SG=$(aws ec2 describe-security-groups --filters Name=group-name,Values=WebSecurityGroup ...)`.
4. **User data:** baixar o `UserData.txt` indicado no laboratório e ver o conteúdo com `cat` (instala o servidor web e a aplicação).
5. **Lançar:** `aws ec2 run-instances` com `--image-id $AMI`, `--subnet-id $SUBNET`, `--security-group-ids $SG`, `--user-data file:///home/ec2-user/UserData.txt`, `--instance-type t3.micro` e uma tag `Name=Web Server`; guardar o retorno em `INSTANCE`.
6. **Esperar:** `aws ec2 describe-instances --instance-ids $INSTANCE` e, com `--query`, só o estado (`pending` até virar `running`).
7. **Testar:** obter o `PublicDnsName` pela CLI, abrir em outra aba e ver a página. Conferir também a instância `Web Server` no console.

**Desafios opcionais** (instância `Misconfigured Web Server`)
1. Tentar conectar por EC2 Instance Connect; diagnosticar e corrigir. Pergunta final: qual era o problema e como corrigiu? Hipótese a validar: falta de regra de entrada SSH (porta 22) no grupo de segurança.
2. Abrir o DNS público no navegador; diagnosticar e corrigir. Hipótese a validar: falta de regra HTTP (porta 80) no grupo de segurança ou servidor web não instalado/iniciado.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Perfil IAM esquecido** (`Bastion-Role`). Sem ele, os comandos da CLI dão erro de permissão.
- **Variáveis perdidas** se a sessão cair; refazer desde o passo da AMI.
- **Aspas e `$(...)` ao colar.** Conferir com `echo $AMI`, `echo $SUBNET`, `echo $SG` antes de lançar.
- **Instância ainda `pending`.** Repetir o comando até `running`.
- **Página não abre.** Usar `http://` e esperar o script de user data terminar.
- **Grupo de segurança do bastion sem regra de SSH.** O Instance Connect pode falhar se a regra padrão tiver sido removida.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Uma instância pode ser criada por console (pontual), por CLI/script (repetível) ou por CloudFormation (recursos relacionados).
- O bastion host é um ponto de entrada controlado para administrar outros recursos.
- Dados do usuário automatizam a instalação do servidor.
- O Parameter Store guarda o ID da AMI atual, evitando IDs desatualizados em scripts.
- `--query` e `--output` filtram a resposta da CLI.
