# Monitorar a infraestrutura: agente do CloudWatch, logs, métricas, eventos e AWS Config

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Usar vários serviços de monitoramento sobre uma instância EC2 chamada `Web Server` (Linux com Apache e a tag `project`): instalar o **agente do CloudWatch** pelo Systems Manager, coletar **logs** e **métricas**, criar um **filtro de métrica e um alarme** para erros 404, ser avisado quando a instância parar (**EventBridge/CloudWatch Events**) e verificar conformidade com o **AWS Config**. Duração prevista: cerca de 60 minutos.

## Serviços e conceitos

| O que | Para que serve |
|---|---|
| Systems Manager Run Command (`AWS-ConfigureAWSPackage`, `AmazonCloudWatch-ManageAgent`) | Instala e configura o agente nas instâncias |
| Parameter Store (`Monitor-Web-Server`) | Guarda a configuração do agente (logs e métricas a coletar) |
| CloudWatch Logs (`HttpAccessLog`, `HttpErrorLog`) | Recebe os logs do Apache |
| Filtro de métrica (`404Errors`, namespace `LogMetrics`) | Conta ocorrências de status 404 nos logs |
| Alarme `404 Errors` + SNS | Avisa por e-mail quando houver muitos 404 |
| Métricas do agente (namespace `CWAgent`) | Memória, disco, CPU por dentro da instância |
| Regra de eventos `Instance_Stopped_Terminated` | Avisa quando a instância é parada ou encerrada |
| AWS Config (`required-tags`, `ec2-volume-inuse-check`) | Audita a conformidade de recursos |

## Passo a passo previsto

**Tarefa 1: instalar o agente do CloudWatch**
1. **Systems Manager > Run Command > Run a command**, documento `AWS-ConfigureAWSPackage`: ação **Install**, nome `AmazonCloudWatchAgent`, versão `latest`, alvo `Web Server` (escolha manual). **Run** e esperar **Success**; ver a saída (mensagem "Successfully installed ..."; se o Step 1 for ignorado por ser Linux, ver o Step 2).
2. **Parameter Store > Create parameter:** nome `Monitor-Web-Server`, descrição `Collect web logs and system metrics`, valor = JSON de configuração do agente (logs `/var/log/httpd/access_log` e `error_log` para os grupos `HttpAccessLog` e `HttpErrorLog`; métricas de CPU, disco, I/O de disco, memória e swap a cada 10 s).
3. **Run Command** com `AmazonCloudWatch-ManageAgent` (filtro por prefixo do nome); opcionalmente ver a definição do documento. Parâmetros: ação **configure**, modo **ec2**, fonte de configuração **ssm**, local `Monitor-Web-Server`, reiniciar **yes**; alvo `Web Server`; **Run** e esperar **Success**.

**Tarefa 2: logs e alarme**
1. **Details > Show:** copiar `WebServerIP`, abrir no navegador (página de teste do Apache) e acrescentar `/start` para gerar um 404.
2. **CloudWatch > Log groups:** devem existir `HttpAccessLog` e `HttpErrorLog` (esperar 1 minuto se faltarem). Abrir o fluxo da instância e achar a linha com o 404.
3. **Filtro de métrica** no `HttpAccessLog` (**Actions > Create metric filter**): padrão `[ip, id, user, timestamp, request, status_code=404, size]`; testar com o fluxo da instância; nome `404Errors`; namespace `LogMetrics`, métrica `404Errors`, valor `1`.
4. **Alarme** a partir do filtro: período 1 minuto; condição maior ou igual a **5**; novo tópico SNS com meu e-mail; nome `404 Errors`, descrição `Alert when too many 404s detected on an instance`. Confirmar a assinatura pelo e-mail. O alarme pode ficar com "Insufficient data" no começo.
5. Gerar pelo menos cinco 404 (páginas inexistentes no IP do servidor), esperar 1 a 2 minutos; o alarme vai a **In alarm** e chega o e-mail `ALARM: "404 Errors"`.

**Tarefa 3: métricas**
1. **EC2 > Instances > Web Server > Monitoring:** métricas externas (CPU, disco, rede).
2. **CloudWatch > Metrics > All metrics > CWAgent:** `device, fstype, host, path` mostra o disco; `host` mostra a memória (métricas por dentro da instância, vindas do agente).

**Tarefa 4: notificações em tempo real**
1. **CloudWatch > Events > Rules > Create rule:** nome `Instance_Stopped_Terminated`; origem **AWS Services**, serviço **EC2**, tipo **EC2 Instance State-change Notification**, estados **stopped** e **terminated**.
2. Alvo: **SNS topic** `Default_CloudWatch_Alarms_Topic`; desmarcar a função de execução; criar a regra.
3. Conferir no SNS a assinatura por e-mail; no EC2 parar o `Web Server` (**Instance state > Stop instance**): chega um e-mail em JSON com o estado.

**Tarefa 5: conformidade com o AWS Config**
1. **Config:** se aparecer **Get started**, avançar e confirmar.
2. **Rules > Add rule** `required-tags`, parâmetro `tag1Key` = `project`. Depois `ec2-volume-inuse-check`.
3. Esperar a avaliação (se aparecer "No resources in scope", esperar mais alguns minutos). Resultado esperado: `required-tags` com a instância conforme (tem a tag `project`) e muitos recursos não conformes; `ec2-volume-inuse-check` com um volume conforme (anexado) e um não conforme (solto).

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Grupos de log não aparecem.** Esperar um minuto; conferir o Run Command da configuração do agente.
- **Colar o JSON do agente.** Precisa ser um JSON válido, sem aspas "inteligentes" nem quebras.
- **Assinatura SNS sem confirmar.** Sem o clique no e-mail, não chega o alerta.
- **Alarme sem dados.** "Insufficient data" é normal até haver tráfego.
- **Botão Next desativado** na criação do filtro: clicar em um campo vazio para mudar o foco.
- **Parar a instância** só depois de configurar a regra de eventos.
- **AWS Config** demora para avaliar; não precisa esperar parado.
- **IP e e-mail reais** não devem ir para o repositório.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- O agente do CloudWatch enxerga o que está dentro da instância (memória, disco), além das métricas externas.
- Logs viram métricas por filtros, e métricas viram alarmes e notificações.
- Eventos do EventBridge reagem a mudanças de estado quase em tempo real.
- O AWS Config avalia continuamente se os recursos seguem regras (por exemplo, etiquetas obrigatórias).
