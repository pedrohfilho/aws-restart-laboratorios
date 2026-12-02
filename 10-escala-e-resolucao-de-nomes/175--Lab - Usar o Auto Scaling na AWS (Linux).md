# Usar o Auto Scaling na AWS (Linux): AMI pela CLI, load balancer e grupo de Auto Scaling

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Criar por **CLI** uma instância de servidor web e uma **AMI** a partir dela; depois, pelo console, montar um **Application Load Balancer**, um **modelo de execução** e um **grupo do Auto Scaling** que cria instâncias quando a carga de CPU sobe. É parecido com o laboratório 174, mas aqui a instância inicial e a AMI saem da linha de comando, e a aplicação tem um botão **Start Stress**. O ambiente já traz a instância `Command Host`, a `Lab VPC` e o grupo `HTTPAccess`. Duração prevista: cerca de 45 minutos.

## Serviços e comandos

| O que | Para que serve |
|---|---|
| EC2 Instance Connect | Terminal na `Command Host` |
| `aws configure` | Confirma região e formato (`json`); a CLI já vem configurada |
| `aws ec2 run-instances` | Cria o servidor web (`t3.micro`, IP público, `UserData.txt`, tag `WebServer`) |
| `aws ec2 wait instance-running` | Espera a instância ficar em execução |
| `aws ec2 describe-instances --query ...` | Obtém o DNS público |
| `aws ec2 create-image` | Cria a AMI `WebServerAMI` |
| ALB `WebServerELB` e grupo de destino `webserver-app` | Distribuem o tráfego; verificação de saúde em `/index.php` |
| Modelo `web-app-launch-template` | AMI + `t3.micro` + `HTTPAccess` |
| Auto Scaling group `Web App Auto Scaling Group` | Mantém de 2 a 4 instâncias, meta de CPU de 50% |

## Passo a passo previsto

**Tarefa 1: AMI pela CLI**
1. **EC2 > Instances**, selecionar `Command Host`, **Connect > EC2 Instance Connect**.
2. Confirmar a região com o `curl` nos metadados e rodar `aws configure` (Enter nas chaves, região e `json`); `cd /home/ec2-user/`.
3. `more UserData.txt` para ver o script que instala o app PHP (as últimas linhas apagam históricos e chaves antes de gerar a imagem).
4. No Vocareum, **Details > Show**, copiar `KEYNAME`, `AMIID`, `HTTPACCESS` e `SUBNETID` para um editor.
5. Montar e rodar o `aws ec2 run-instances` com esses valores. O retorno é o `InstanceId` (anotar).
6. `aws ec2 wait instance-running --instance-ids <ID>`; depois obter o DNS público com `describe-instances` e abrir `http://<dns>/index.php` (esperar cerca de 5 minutos; **não** clicar em Start Stress ainda).
7. `aws ec2 create-image --name WebServerAMI --instance-id <ID>` (a instância é reiniciada para garantir a integridade da imagem).

**Tarefa 2: ambiente de Auto Scaling (console)**
1. **Load Balancers > Create > Application Load Balancer** `WebServerELB`, `Lab VPC`, `Public Subnet 1` e `2`, grupo de segurança `HTTPAccess` (remover o `default`).
2. **Create target group** (outra aba): tipo **Instances**, nome `webserver-app`, caminho de saúde `/index.php`; sem registrar alvos. Voltar, atualizar e escolher `webserver-app` como destino. Criar e copiar o DNS do load balancer.
3. **Launch Templates > Create**: `web-app-launch-template`, orientação para Auto Scaling, AMI `WebServerAMI` (aba My AMIs), `t3.micro`, sem chave, grupo `HTTPAccess`.
4. **Create Auto Scaling group** `Web App Auto Scaling Group`: `Lab VPC`, sub-redes **privadas** 1 e 2; anexar ao grupo `webserver-app | HTTP`; ligar a verificação de saúde do ELB; capacidade desejada 2, mínima 2, máxima 4; política de rastreamento de destino com CPU média e meta 50; tag `Name = WebApp`. Se `t3.micro` não estiver disponível, usar `t2.micro`.

**Tarefa 3: verificar**
1. **Instances:** duas `WebApp` em `Initializing` até `2/2 checks passed`.
2. **Target Groups > webserver-app > Targets:** esperar `healthy`.

**Tarefa 4: testar a escala**
1. Abrir o DNS do load balancer e clicar em **Start Stress** (a CPU de uma instância vai a 100%).
2. **Auto Scaling Groups > Web App Auto Scaling Group > Activity:** em alguns minutos aparece uma nova instância.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Placeholders no `run-instances`** (`KEYNAME`, `AMIID`, `HTTPACCESS`, `SUBNETID`): trocar todos antes de rodar.
- **Guardar o `InstanceId`** para os comandos seguintes.
- **Clicar em Start Stress cedo demais** (antes da AMI e do grupo estarem prontos).
- **Sub-redes privadas.** O lab cita `10.0.2.0/24` e `10.0.4.0/24`; conferir o nome `Private Subnet 1 e 2` na lista.
- **Caminho de saúde errado.** Deve ser `/index.php`, senão os alvos ficam `unhealthy`.
- **Esperar a AMI ficar `available`** antes de criar o modelo.
- **Esperar a escala.** Pode levar vários minutos; atualizar a aba Activity.
- **Instância `WebServer` original** continua rodando; ao final, o End Lab encerra tudo.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- É possível criar instâncias e AMIs só com a CLI (automação repetível).
- Load balancer, modelo de execução e Auto Scaling trabalham juntos para disponibilidade e elasticidade.
- Políticas de rastreamento de destino mantêm uma métrica (CPU) perto de um alvo.
- O botão de estresse mostra, na prática, a escala acontecendo.
