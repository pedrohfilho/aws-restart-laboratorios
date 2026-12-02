# Otimizar a utilização: reduzir a instância do café e estimar a economia com o AWS Pricing Calculator

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Depois da migração do banco do café para o Amazon RDS (laboratório 179), o banco local não é mais usado. Neste laboratório faço o papel de quem reduz custos: **desinstalar o MariaDB** da instância, **trocar o tipo de `t3.small` para `t3.micro`** e usar o **AWS Pricing Calculator** para estimar o custo mensal antes e depois. O ambiente traz a `CafeInstance` (com o site e o banco local desativado) e a `CLI Host`; o RDS é criado na preparação do laboratório, então o início pode demorar. Duração prevista: cerca de 50 minutos.

## Serviços e comandos

| O que | Para que serve |
|---|---|
| SSH (PuTTY com `.ppk` ou `ssh -i labsuser.pem ec2-user@<ip>`) | Entrar na `CafeInstance` e na `CLI Host` (duas sessões) |
| `aws configure` | Chaves, segredo, região e formato `json`, nas duas instâncias |
| `sudo systemctl stop mariadb` e `sudo yum -y remove mariadb-server` | Para e desinstala o banco local |
| `aws ec2 describe-instances --filters ... --query ...` | Descobre o ID da instância e confere estado, tipo, DNS e IP |
| `aws ec2 stop-instances` / `modify-instance-attribute` / `start-instances` | Para, troca o tipo e inicia de novo |
| AWS Pricing Calculator (`calculator.aws`) | Estima o custo mensal |

## Passo a passo previsto

**Tarefa 1: otimizar**
1. Esperar a preparação (o RDS é criado antes da `CafeInstance`). Conectar por SSH à `CafeInstance` (Windows: baixar o `.ppk` em **Details > Show**; macOS/Linux: `.pem` e `chmod 400`).
2. Descobrir a região (`curl` nos metadados) e rodar `aws configure` (chave e segredo de **Details > Show**).
3. Abrir uma **segunda sessão SSH**, na `CLI Host`, e rodar `aws configure` também. Deixar as duas abertas.
4. Na `CafeInstance`: `sudo systemctl stop mariadb` e `sudo yum -y remove mariadb-server` (deve aparecer `Complete!`). Fechar essa sessão.
5. Na `CLI Host`: obter o ID da `CafeInstance` com `describe-instances` filtrando pela tag `Name`.
6. `stop-instances` com o ID; depois `modify-instance-attribute --instance-id <ID> --instance-type "{\"Value\": \"t3.micro\"}"` (sem saída se der certo); depois `start-instances`.
7. Repetir `describe-instances --query` com `InstanceType`, `PublicDnsName`, `PublicIpAddress` e `State.Name` até o estado `running`. O DNS e o IP **mudam** depois de reiniciar; anotar os novos.
8. Abrir `http://<novo-DNS>/cafe` e testar as funções do site.

**Tarefa 2: estimar custos no Pricing Calculator**
1. **Antes da otimização** (`calculator.aws` > **Create estimate**): região da `CafeInstance`;
   - **EC2:** configuração avançada, Linux, uso constante, 1 instância, tipo `t3.small`, On-Demand, EBS gp2 de 40 GB, sem snapshot;
   - **RDS for MariaDB:** região igual, Standard (single-AZ), `db.t3.micro`, 1 instância, On-Demand, gp2 de 20 GB.
   Salvar e compartilhar (copiar o link público), exportar o CSV (**Action > Export estimate**) e anotar o total mensal.
2. **Depois da otimização:** em **Edit** do item de EC2, trocar o tipo para `t3.micro` e o EBS para 20 GB; salvar, exportar o CSV e anotar o total.
3. **Economia:** diferença entre os dois totais. Pelos números do roteiro (de abril de 2020, só demonstração): antes cerca de US$ 35,60 (RDS 14,71 e EC2 20,89), depois cerca de US$ 25,18 (EC2 10,47 e RDS 14,71), economia de cerca de **US$ 10,42 por mês**. Os preços atuais podem ser outros.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Preparação demorada.** Se a `CafeInstance` ainda não existir, esperar o RDS ser criado.
- **Duas sessões SSH.** Não fechar a da `CLI Host`; só a da `CafeInstance` pode ser fechada depois de remover o MariaDB.
- **Trocar o tipo com a instância ligada.** Só funciona com ela **parada**.
- **IP e DNS novos** depois do reinício: usar os novos no navegador.
- **Aspas no `--instance-type`.** Escapar as aspas internas como no roteiro.
- **Região do calculador diferente da região da instância.** O preço muda por região.
- **Preços do roteiro são antigos.** Usar o valor que o calculador mostrar na hora.
- **Placeholders** (`<CafeInstance Instance ID>`, `<public-ip>`): trocar sem os `< >`.

## O que observei

_(preencher ao executar; anotar os totais mensais antes e depois e a economia)_

## O que aprendi (previsto)

- Reduzir custos começa por remover o que não é mais usado e ajustar o tamanho dos recursos ao uso real (*right-sizing*).
- O tipo da instância só muda com ela parada, e o IP público muda ao reiniciar.
- O AWS Pricing Calculator permite comparar cenários antes de decidir.
- Pequenas economias por recurso somam bastante em escala.
