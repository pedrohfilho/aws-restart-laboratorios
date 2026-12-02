# Solucionar problemas de uma VPC e analisar VPC Flow Logs

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Diagnosticar por que um servidor web em uma VPC não responde nem aceita SSH, usando principalmente a **AWS CLI**, e depois analisar os **VPC Flow Logs** para ver as tentativas rejeitadas. O ambiente traz duas VPCs, instâncias EC2 (incluindo `CLI Host` e o `Cafe Web Server` na sub-rede pública da `VPC1`) e demora cerca de 10 minutos para ficar pronto. O laboratório tem **dois problemas propositais** de rede. Duração prevista: cerca de 75 minutos.

## Serviços e comandos

| O que | Para que serve |
|---|---|
| EC2 Instance Connect | Terminal na `CLI Host` (e teste de acesso ao servidor web) |
| `aws s3api create-bucket` | Bucket `flowlog######` para guardar os logs |
| `aws ec2 create-flow-logs` | Captura todo o tráfego IP da `VPC1` e envia ao S3 |
| `aws ec2 describe-instances --query ...` | Mostra estado, IP, grupos de segurança e sub-rede do servidor |
| `nmap <ip>` | Varre as portas abertas |
| `aws ec2 describe-security-groups` | Confere regras do grupo de segurança |
| `aws ec2 describe-route-tables` / `create-route` | Confere e cria rotas |
| `aws ec2 describe-network-acls` / `delete-network-acl-entry` | Confere e remove regras da ACL de rede |
| `gunzip`, `grep`, `head`, `wc -l`, `date -d @` | Análise dos logs |

## Passo a passo previsto

**Tarefa 1: conectar e configurar a CLI**
1. **Vocareum > Details > Show**: copiar os valores (chave, segredo, `WebServerIP`, IDs da VPC, sub-rede, grupo de segurança etc.).
2. **EC2 > Instances > CLI Host > Connect > EC2 Instance Connect**; `aws configure` com chave, segredo, `us-west-2` e `json`.

**Tarefa 2: criar os Flow Logs**
1. Criar o bucket `flowlog` + 6 números aleatórios em `us-west-2` (se o nome já existir, trocar os números).
2. Obter o ID da `VPC1` com `describe-vpcs` filtrando pela tag `Name`.
3. `create-flow-logs` com tipo de recurso VPC, tráfego `ALL`, destino `s3` e o ARN do bucket (ignorar o aviso "Unsuccessful", se aparecer).
4. `describe-flow-logs`: deve mostrar `ACTIVE` e o destino no seu bucket.

**Tarefa 3: diagnosticar**
1. Abrir `http://<WebServerIP>` no navegador: não carrega (esperado).
2. `describe-instances` filtrando pelo IP; usar `--query` para ver estado, IP privado, ID, grupos de segurança, sub-rede e chave. A instância está `running`.
3. Tentar o **EC2 Instance Connect** ao `Cafe Web Server`: falha (esperado).
4. **Desafio 1 (site não abre):** instalar `nmap` na `CLI Host` (`sudo yum install -y nmap`) e varrer o IP; ver o grupo de segurança (porta 22 e 80); ver a **tabela de rota da sub-rede pública** com `describe-route-tables --filter "Name=association.subnet-id,Values=..."`. Hipótese a validar: falta a rota `0.0.0.0/0` para o internet gateway. Corrigir com `aws ec2 create-route` (precisa do `route-table-id` e do `gateway-id`, este último também por `describe-internet-gateways`). Atualizar a página: aparece "Hello From Your Web Server!".
5. **Desafio 2 (SSH ainda falha):** o grupo de segurança permite a porta 22 e a rota está certa. Conferir a **ACL de rede** da sub-rede com `describe-network-acls` e procurar uma entrada que negue o tráfego. Hipótese a validar: uma regra de negação (deny) bloqueando SSH; removê-la com `delete-network-acl-entry` (precisa do ID da ACL, número da regra e sentido). Reconectar por Instance Connect e rodar `hostname`: deve mostrar `web-server`.

**Tarefa 4: analisar os Flow Logs**
1. Na `CLI Host`: `mkdir flowlogs` e `cd flowlogs`; `aws s3 ls` para ver o nome do bucket.
2. `aws s3 cp s3://<bucket>/ . --recursive` baixa os arquivos para uma subpasta `AWSLogs/<conta>/vpcflowlogs/us-west-2/aaaa/mm/dd/`; entrar nela (`cd`, com Tab) e `gunzip *.gz`.
3. `head <arquivo>` mostra o cabeçalho (IP de origem na 4ª coluna, porta de destino na 7ª, horários em Unix e ação `ACCEPT` ou `REJECT`).
4. `grep -rn REJECT .` lista as rejeições; `| wc -l` conta; `grep -rn 22 . | grep REJECT` filtra as de SSH.
5. Descobrir meu IP público pelo grupo de segurança `WebSecurityGroup` (editar regras de entrada, origem **My IP**, copiar o IP sem o `/32` e **cancelar** sem salvar nada).
6. `grep -rn 22 . | grep REJECT | grep <meu-ip>`: o número de linhas deve igualar as tentativas de SSH que falharam.
7. Conferir que o ID da interface de rede do log é o do servidor: `aws ec2 describe-network-interfaces --filters "Name=association.public-ip,Values=..."`.
8. Converter um horário com `date -d @<timestamp>` e comparar com `date`.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Esperar os 10 minutos iniciais** de preparação do ambiente.
- **Nome do bucket repetido.** Trocar os 6 números.
- **Placeholders** (`<vpc-id>`, `<WebServerIP>`, `<flowlog######>`, subnets): trocar sem `< >`; os valores estão em **Details > Show**.
- **Descobrir a causa na ordem certa.** Grupo de segurança (nível da instância), tabela de rota e ACL de rede (nível da sub-rede) são três camadas diferentes.
- **ACL de rede é stateless.** Regras de entrada e de saída precisam permitir o tráfego.
- **Dados do log só aparecem depois de alguns minutos.** Se o `s3 cp` vier vazio, esperar e repetir.
- **Alterar grupos de segurança por engano.** Na etapa de "My IP" apenas copiar o IP e cancelar.
- **Não publicar** IPs reais, IDs de conta ou chaves.

## O que observei

_(preencher ao executar; anotar as duas causas reais e as correções aplicadas)_

## O que aprendi (previsto)

- Fluxo de diagnóstico de rede: instância, grupo de segurança, rota e ACL, nessa ordem.
- Diferença entre grupo de segurança (stateful, por instância) e ACL de rede (stateless, por sub-rede).
- Flow Logs registram aceitos e rejeitados e ajudam a provar o que aconteceu.
- `grep` resolve análises simples; o Athena é a opção para análise em escala.
