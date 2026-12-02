# Monitorar uma instância EC2 com CloudWatch e SNS

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Criar um alerta que avisa por e-mail quando a CPU de uma instância passa de um limite, e testar provocando um pico de CPU. A ideia de segurança: um pico inesperado pode indicar que alguém tomou o controle da instância (por exemplo, com malware). O ambiente tem uma instância EC2 chamada `Stress Test`, acessada pelo Session Manager. Duração prevista: cerca de 60 minutos.

## Serviços e comandos

| O que | Para que serve |
|---|---|
| Amazon SNS (tópico e assinatura) | Envia a notificação por e-mail |
| Amazon CloudWatch, métricas | Mostra `CPUUtilization` por instância |
| Alarme do CloudWatch | Dispara quando a métrica passa do limite e aciona o SNS |
| Painel (dashboard) do CloudWatch | Tela única com os gráficos escolhidos |
| `sudo stress --cpu 10 -v --timeout 400s` | Carrega a CPU a 100% por 400 segundos |
| `top` | Mostra o uso de CPU em tempo real |

## Passo a passo previsto

**Tarefa 1: SNS**
1. Em **Simple Notification Service > Topics > Create topic**: tipo **Standard**, nome `MyCwAlarm`.
2. Na aba **Subscriptions > Create subscription**: protocolo **Email** e um e-mail meu válido.
3. Abrir o e-mail de confirmação e clicar em **Confirm subscription**. Em **Subscriptions**, o status deve virar **Confirmed**.

**Tarefa 2: alarme**
1. Em **CloudWatch > Metrics > All metrics > EC2 > Per-Instance Metrics**, marcar `CPUUtilization` da instância `Stress Test` e ver o gráfico perto de zero (as métricas podem levar de 5 a 10 minutos para aparecer).
2. Em **Alarms > Create alarm > Select metric**, escolher a mesma métrica.
3. Estatística **Average**, período **1 minuto**, tipo **Static**, condição **Greater** que **60**.
4. Ação: estado **In alarm**, tópico existente `MyCwAlarm`.
5. Nome `LabCPUUtilizationAlarm` e descrição livre; revisar e **Create alarm**.

**Tarefa 3: testar**
1. No Vocareum, **AWS Details** e abrir o link `EC2InstanceURL` em uma aba (terminal da instância).
2. Rodar `sudo stress --cpu 10 -v --timeout 400s`.
3. Abrir o mesmo link em outra aba e rodar `top` para ver a CPU alta.
4. No CloudWatch, abrir `LabCPUUtilizationAlarm` e atualizar a cada minuto até o status ficar **In alarm**.
5. Conferir no e-mail a notificação da AWS.

**Tarefa 4: painel**
1. **Dashboards > Create dashboard**, nome `LabEC2Dashboard`.
2. Widget do tipo **Line**, métrica EC2 > Per-Instance Metrics, `CPUUtilization` da `Stress Test`; **Create widget** e **Save dashboard**.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Assinatura continua "Pending confirmation".** Falta clicar no link do e-mail; checar também a caixa de spam.
- **Métrica da instância não aparece.** O CloudWatch leva de 5 a 10 minutos depois que a instância é criada.
- **Alarme demora a mudar.** Precisa de alguns minutos; atualizar o gráfico a cada minuto.
- **E-mail não chega.** Conferir o endereço da assinatura e se está confirmada.
- **Duas abas de terminal.** Uma roda o `stress`, a outra o `top`; não fechar a primeira antes do fim do teste (400 s).

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Log e monitoramento trabalham juntos para manter desempenho e segurança dentro do esperado.
- Alarme + SNS transforma uma métrica em aviso para a pessoa responsável.
- Um uso de CPU fora do padrão é um sinal de alerta de segurança.
- Painéis do CloudWatch reúnem as métricas importantes em uma tela.
