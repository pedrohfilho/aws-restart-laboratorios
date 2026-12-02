# Trabalhar com o AWS Lambda: relatório diário de vendas (layer, funções, SNS e agendamento)

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Implantar uma solução **serverless** que gera um relatório de vendas do site Café e o envia por e-mail todos os dias. Duas funções Lambda trabalham juntas: `salesAnalysisReportDataExtractor` consulta o banco MySQL do café (`cafe_db`, em uma instância EC2 LAMP) e `salesAnalysisReport` formata o resultado e publica em um tópico SNS. Um evento agendado do CloudWatch/EventBridge dispara a função principal de segunda a sábado às 20h. As credenciais do banco ficam no Parameter Store. O código Python é fornecido, então o foco é implantar, configurar e testar. Há **um erro proposital** de rede para diagnosticar. Duração prevista: cerca de 60 minutos.

## Fluxo da solução

| Passo | O que acontece |
|---|---|
| 1 | O evento agendado chama `salesAnalysisReport` |
| 2 | Ela chama `salesAnalysisReportDataExtractor` |
| 3 e 4 | A extratora consulta `cafe_db` e devolve os dados |
| 5 | A principal monta a mensagem e publica em `salesAnalysisReportTopic` |
| 6 | O SNS envia o e-mail ao administrador |

## Serviços e conceitos

| O que | Para que serve |
|---|---|
| IAM (`salesAnalysisReportRole` e `salesAnalysisReportDERole`) | Funções com política de logs, SNS, leitura do SSM, invocar Lambda e acesso à VPC |
| Camada Lambda (layer) `pymysqlLibrary` | Biblioteca PyMySQL compartilhada entre funções |
| Funções Lambda (Python 3.9) | Código que roda sem servidor |
| Parameter Store (`/cafe/dbUrl`, `dbName`, `dbUser`, `dbPassword`) | Credenciais do banco |
| SNS `salesAnalysisReportTopic` | Envia o relatório por e-mail |
| EventBridge (regra agendada, expressão `cron`) | Dispara a função em horários fixos |
| CloudWatch Logs | Diagnóstico de erros |

## Passo a passo previsto

**Tarefa 1: observar as funções do IAM**
1. **IAM > Roles**, buscar `sales` e abrir `salesAnalysisReportRole`: confiança em `lambda.amazonaws.com` e quatro políticas (SNS, leitura do SSM, logs básicos e invocação de Lambda).
2. Abrir `salesAnalysisReportDERole`: confiança em Lambda, logs básicos e acesso à VPC.

**Tarefa 2: layer e função extratora**
1. Baixar os dois arquivos `.zip` indicados no laboratório (`pymysql-v3.zip` e `salesAnalysisReportDataExtractor-v3.zip`).
2. **Lambda > Layers > Create layer:** nome `pymysqlLibrary`, descrição `PyMySQL library modules`, enviar o `.zip`, runtime **Python 3.9**.
3. **Functions > Create function:** do zero, `salesAnalysisReportDataExtractor`, Python 3.9, função existente `salesAnalysisReportDERole`.
4. Adicionar a camada personalizada `pymysqlLibrary` (versão 1).
5. **Runtime settings > Edit:** handler `salesAnalysisReportDataExtractor.lambda_handler`; **Upload from > .zip file** com o código; salvar e ler o código.
6. **Configuration > VPC > Edit:** `Cafe VPC`, sub-rede `Cafe Public Subnet 1`, grupo de segurança `CafeSecurityGroup`.

**Tarefa 3: testar a extratora e achar o erro**
1. No **Systems Manager > Parameter Store**, copiar os quatro parâmetros `/cafe/db...`.
2. Na aba **Test** da função: novo evento `SARDETestEvent` com um JSON contendo `dbUrl`, `dbName`, `dbUser` e `dbPassword` (valores entre aspas). **Test**.
3. **Falha esperada:** "Task timed out after 3.00 seconds".
4. Diagnóstico (pista do laboratório): o MySQL escuta na porta **3306**; a função não consegue conectar. Verificar as regras de entrada do grupo de segurança usado pela instância do banco e **adicionar a regra da porta 3306**. Testar de novo: resultado `succeeded` com `statusCode 200` e `body` vazio (ainda sem pedidos).
5. Abrir o site do café (`http://<IP-público>/cafe`, o IP está em **Details > Show** ou na instância `CafeInstance`), fazer pedidos em **Menu** e testar de novo: o `body` agora traz as quantidades por produto.

**Tarefa 4: notificações**
1. **SNS > Topics > Create topic:** padrão, nome `salesAnalysisReportTopic`, nome de exibição `SARTopic`. Copiar o ARN.
2. **Create subscription:** protocolo **Email**, meu e-mail; confirmar pelo e-mail recebido.

**Tarefa 5: função principal `salesAnalysisReport`**
1. **EC2 > Instances**, `CLI Host` > **Connect > EC2 Instance Connect**.
2. `aws configure` (chave e segredo de **Details > Show**, região `us-west-2`, `json`).
3. `cd activity-files` e `ls` para ver o `salesAnalysisReport-v2.zip`.
4. No IAM, copiar o ARN de `salesAnalysisReportRole`.
5. Criar a função com `aws lambda create-function`, indicando nome `salesAnalysisReport`, runtime `python3.9`, o `.zip`, handler `salesAnalysisReport.lambda_handler`, região e o ARN da função (trocando os placeholders).
6. No console: **Configuration > Environment variables:** chave `topicARN` com o ARN do tópico SNS.
7. **Test** com o evento padrão `SARTestEvent`; resultado esperado: `Sale Analysis Report sent.` e um e-mail "Daily Sales Analysis Report". Se der timeout na primeira vez, testar de novo ou aumentar o timeout (Configuration > General configuration).
8. **Add trigger > EventBridge (CloudWatch Events):** nova regra `salesAnalysisReportDailyTrigger`, tipo **Schedule expression**, com `cron(...)` para daqui a 5 minutos (hora em **UTC**; exemplo: `cron(35 11 ? * MON-SAT *)`). Esperar o e-mail agendado.
9. **Pergunta do desafio:** a expressão de produção seria às 20h, de segunda a sábado. Em UTC, algo como `cron(0 20 ? * MON-SAT *)` (a validar, ajustando o fuso se necessário).

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Timeout de 3 s na extratora.** Quase sempre é a porta 3306 faltando no grupo de segurança do banco.
- **JSON do evento de teste.** Valores entre aspas e sem os sinais `< >`.
- **Handler errado.** Tem de ser `salesAnalysisReportDataExtractor.lambda_handler`.
- **Layer e função com runtime diferente.** Ambos em Python 3.9.
- **Corpo vazio no primeiro teste.** Faltam pedidos no banco; fazer pedidos no site.
- **Assinatura SNS não confirmada** ou variável `topicARN` ausente: o e-mail não chega.
- **Fuso horário do cron.** Em UTC; converter para o horário local ao testar.
- **Não publicar** credenciais do banco nem chaves de acesso.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Camadas evitam repetir bibliotecas em várias funções.
- Funções do IAM definem o que cada Lambda pode acessar (menor privilégio).
- Funções em VPC dependem de grupos de segurança e sub-redes corretos.
- Parameter Store guarda credenciais fora do código.
- EventBridge agenda tarefas com expressões `cron` (em UTC).
- Logs do CloudWatch são o primeiro lugar para diagnosticar erros em Lambda.
