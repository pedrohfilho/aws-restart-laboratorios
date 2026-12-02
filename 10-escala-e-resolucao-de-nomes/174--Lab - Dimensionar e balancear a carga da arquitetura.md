# Dimensionar e balancear a carga da arquitetura (AMI, ALB, Launch Template e Auto Scaling)

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Transformar um único servidor web em uma arquitetura que se ajusta sozinha: criar uma **AMI** a partir do servidor, um **Application Load Balancer** em duas zonas, um **modelo de execução** e um **grupo do Auto Scaling** em sub-redes privadas, e provar que ele cria instâncias quando a carga sobe (alarmes do CloudWatch). O ambiente já traz a `Lab VPC` (sub-redes públicas e privadas em duas zonas), o grupo `Web Security Group` e a instância `Web Server 1`. Duração prevista: cerca de 45 minutos.

## Serviços e conceitos

| O que | Para que serve |
|---|---|
| AMI | Cópia do disco do servidor para criar instâncias idênticas |
| Application Load Balancer (`LabELB`) | Distribui o tráfego HTTP entre instâncias em várias zonas |
| Grupo de destino (`lab-target-group`) | Lista de instâncias que recebem o tráfego e passam por verificação de saúde |
| Modelo de execução (launch template) | Receita das instâncias: AMI, tipo, grupo de segurança |
| Auto Scaling group | Mantém o número desejado de instâncias e escala conforme a carga |
| Política de rastreamento de destino | Mantém a CPU média perto de 50% |
| Alarmes `AlarmHigh` e `AlarmLow` (CloudWatch) | Criados pelo Auto Scaling; disparam o aumento e a redução |

## Passo a passo previsto

**Tarefa 1: criar a AMI**
1. **EC2 > Instances**, selecionar `Web Server 1`, **Actions > Image and templates > Create image**.
2. Nome `Web Server AMI`, descrição `Lab AMI for Web Server`. Anotar o ID da AMI.

**Tarefa 2: criar o load balancer**
1. **Load Balancers > Create load balancer > Application Load Balancer**, nome `LabELB`.
2. Rede: `Lab VPC`, as duas zonas, com `Public Subnet 1` e `Public Subnet 2`.
3. Grupo de segurança: remover o `default` e escolher `Web Security Group`.
4. Em **Listeners and routing**, **Create target group**: tipo **Instances**, nome `lab-target-group`, avançar sem registrar alvos e criar. Voltar, atualizar a lista e escolher `lab-target-group` como destino padrão.
5. **Create load balancer**. Copiar o **DNS name** para um editor.

**Tarefa 3: modelo de execução**
1. **Launch Templates > Create launch template**: nome `lab-app-launch-template`, descrição `A web server for the load test app`, marcar a orientação para Auto Scaling.
2. AMI: aba **My AMIs**, `Web Server AMI`. Tipo `t3.micro`. Sem par de chaves. Grupo de segurança `Web Security Group`.
3. **Create launch template**.

**Tarefa 4: grupo do Auto Scaling**
1. Com o modelo selecionado: **Actions > Create Auto Scaling group**, nome `Lab Auto Scaling Group`.
2. Rede: `Lab VPC`, sub-redes privadas `Private Subnet 1 (10.0.1.0/24)` e `Private Subnet 2 (10.0.3.0/24)`.
3. Balanceamento: anexar ao load balancer existente, grupo de destino `lab-target-group | HTTP`; verificação de saúde tipo **ELB**.
4. Tamanho: desejado 2, mínimo 2, máximo 4. Política **Target tracking** com **Average CPU utilization** e meta **50**.
5. Pular notificações; tag `Name = Lab Instance`; **Create Auto Scaling group**. Se o `t3.micro` der erro de indisponibilidade, refazer a tarefa com `t2.micro`.

**Tarefa 5: verificar o balanceamento**
1. **Instances**: devem aparecer duas instâncias `Lab Instance` (atualizar se não vierem).
2. **Target Groups > lab-target-group**: esperar os dois alvos ficarem **healthy**.
3. Abrir o DNS do load balancer em outra aba: aparece a aplicação **Load Test**.

**Tarefa 6: testar o Auto Scaling**
1. **CloudWatch > Alarms > All alarms**: dois alarmes criados pelo grupo; abrir o `AlarmHigh` (estado **OK**).
2. Na aba da aplicação, clicar em **Load Test** ao lado do logo da AWS para gerar carga (deixar a aba aberta).
3. No CloudWatch, atualizar a cada minuto até o `AlarmHigh` ficar **In alarm** (em menos de 5 minutos; precisa passar de 50% por mais de 3 minutos).
4. **EC2 > Instances**: mais de duas `Lab Instance` em execução.

**Tarefa 7: limpeza**
1. Selecionar só `Web Server 1` e **Instance state > Terminate instance**.

**Desafio opcional:** conectar a uma das instâncias por EC2 Instance Connect, configurar credenciais (Details > AWS CLI) e criar uma AMI com `aws ec2 create-image` (precisa do ID da instância e do nome da AMI).

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Criar o grupo de destino em outra aba** e esquecer de atualizar a lista no load balancer.
- **Grupo de segurança `default` ainda no load balancer.** Trocar pelo `Web Security Group`.
- **Sub-redes erradas.** O load balancer usa as públicas; o Auto Scaling usa as privadas.
- **`t3.micro` indisponível.** Usar `t2.micro`.
- **Alvos `unhealthy`.** Esperar alguns minutos; conferir o grupo de segurança e a verificação de saúde.
- **Alarme demora.** O `AlarmHigh` pode levar até 5 minutos; manter a aba Load Test aberta.
- **Instâncias novas demoram a aparecer** na lista; atualizar.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Uma AMI padroniza servidores idênticos.
- O load balancer distribui o tráfego e só envia para alvos saudáveis (alta disponibilidade entre zonas).
- O Auto Scaling mantém o mínimo de instâncias e escala para fora e para dentro com base em alarmes.
- Colocar as instâncias em sub-redes privadas e o load balancer em sub-redes públicas é uma boa prática de segurança.
