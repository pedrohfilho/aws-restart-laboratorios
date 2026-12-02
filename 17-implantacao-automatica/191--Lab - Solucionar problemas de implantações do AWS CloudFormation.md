# Solucionar problemas de implantações do AWS CloudFormation (rollback, drift e exclusão que falha)

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Praticar o diagnóstico de pilhas do CloudFormation pela AWS CLI: consultar JSON com **JMESPath**, entender por que uma pilha falha e faz **rollback**, evitar o rollback para ler os logs da instância, corrigir o modelo, detectar **drift** (alteração manual fora do CloudFormation) e resolver uma **exclusão que falha** por causa de um bucket com objetos. O ambiente tem uma instância `CLI Host` na `VPC2`. O modelo `template1.yaml` cria uma VPC com sub-rede pública, a instância `Web Server`, um `WaitCondition`/`WaitHandle`, um bucket S3 e o grupo `WebServerSG`. Duração prevista: cerca de 75 minutos.

## Conceitos e comandos

| O que | Para que serve |
|---|---|
| JMESPath (`jmespath.org`, `--query`) | Filtra e formata JSON |
| `aws cloudformation create-stack` (`--on-failure DO_NOTHING`) | Cria a pilha; com `DO_NOTHING` não faz rollback quando falha |
| `describe-stack-resources` / `describe-stacks` / `describe-stack-events` | Estado dos recursos, da pilha e dos eventos (use `--query` para ver só `CREATE_FAILED`) |
| `WaitCondition` + `#!/bin/bash -e` no user data | A pilha só sucede se o script terminar sem erros |
| `tail /var/log/cloud-init-output.log`, `/var/lib/cloud/instance/scripts/part-001` | Logs e script de user data na instância |
| `detect-stack-drift`, `describe-stack-resource-drifts` | Detecta e detalha alterações manuais |
| `delete-stack` (`--retain-resources`) | Exclui a pilha mantendo recursos escolhidos |
| `watch -n 5 -d` | Repete um comando a cada 5 s e destaca mudanças |

## Passo a passo previsto

**Tarefa 1: praticar JMESPath em `jmespath.org`**
1. Substituir o documento por uma lista `desserts` (nome e preço de três sobremesas) e testar, **sem apertar Enter**: `desserts`, `desserts[1]` (índices começam em 0), `desserts[0].name`, `desserts[0].[name,price]`, `desserts[].name` e o filtro `desserts[?name=='Carrot cake']`.
2. Trocar o documento por `StackResources` (VPC, sub-rede, instância) e achar o `LogicalResourceId` da instância: `StackResources[?ResourceType == 'AWS::EC2::Instance'].LogicalResourceId`.

**Tarefa 2: criar e diagnosticar a pilha**
1. Conectar por SSH à `CLI Host` (Windows: PuTTY com `.ppk`; macOS/Linux: `chmod 400` e `ssh -i labsuser.pem ec2-user@<ip>`), descobrir a região e rodar `aws configure` (chave, segredo, região, `json`).
2. `less template1.yaml` para ler (parâmetros `AmazonLinuxAMIID` e `KeyName`; recursos; saídas com o nome do bucket e o IP público); sair com `q`.
3. `create-stack --stack-name myStack --template-body file://template1.yaml --capabilities CAPABILITY_NAMED_IAM --parameters ParameterKey=KeyName,ParameterValue=vockey`.
4. Acompanhar com `watch ... describe-stack-resources --query ... --output table` (3 a 5 minutos). **Falha esperada:** depois de quase tudo criado, os recursos começam a ser apagados (rollback).
5. `describe-stacks` (`CREATE_FAILED`, depois `ROLLBACK_IN_PROGRESS` e `ROLLBACK_COMPLETE`) e `describe-stack-events --query "StackEvents[?ResourceStatus == 'CREATE_FAILED']"`: o motivo é o **timeout do `WaitCondition`**. Como a instância foi apagada, não há log para ler.
6. `delete-stack --stack-name myStack` (a pilha em `ROLLBACK_COMPLETE` continua existindo).
7. Recriar a pilha com `--on-failure DO_NOTHING`, esperar o `WaitCondition` falhar (os outros recursos ficam `CREATE_COMPLETE`) e confirmar de novo o motivo.
8. Pegar o IP da instância `Web Server` com `describe-instances` filtrando pela tag `Name`, abrir **uma nova sessão SSH** nela (o prompt deve mostrar `web-server`) e rodar `tail -50 /var/log/cloud-init-output.log`: aparece **"No package http available"** e o aviso de que o `part-001` falhou. `sudo cat /var/lib/cloud/instance/scripts/part-001` mostra o user data, cuja primeira linha tem `-e` (qualquer erro interrompe o script e o sinal de sucesso nunca chega ao `WaitCondition`).
9. **Corrigir:** na `CLI Host`, `vim template1.yaml`, ir à linha 128 (`:128`) e trocar `http` por **`httpd`** (nome do pacote Apache); salvar (`:wq`) e conferir com `cat template1.yaml | grep httpd` (devem aparecer três linhas, incluindo o `yum install -y httpd`).
10. `delete-stack`, esperar sumir (`DELETE_IN_PROGRESS`) e recriar com `--on-failure DO_NOTHING`. Esperar `CREATE_COMPLETE`; nas saídas aparecem o IP e o bucket. Abrir o IP no navegador: "Hello from your web server!".

**Tarefa 3: drift (alteração manual)**
1. No console, **EC2 > Instances > Web Server > Security >** `WebServerSG` > **Edit inbound rules:** na regra SSH, trocar a origem para **My IP** e salvar.
2. Na `CLI Host`, guardar o nome do bucket em `bucketName` com `describe-stacks --query ...` e `--output text`; criar um arquivo (`touch myfile`), enviar com `aws s3 cp myfile s3://$bucketName/` e conferir com `aws s3 ls`.
3. `aws cloudformation detect-stack-drift --stack-name myStack`; acompanhar com `describe-stack-drift-detection-status` (resultado `DRIFTED`).
4. `describe-stack-resources --query ...DriftInformation.StackResourceDriftStatus... --output table`: tudo `IN_SYNC`, menos o `WebServerSG`, `MODIFIED`. O bucket segue `IN_SYNC` (apenas adicionar arquivos não conta como drift).
5. `describe-stack-resource-drifts --stack-resource-drift-status-filters MODIFIED`: `PropertyDifferences` mostra a porta 22 aberta só para o meu IP em vez de `0.0.0.0/0`, como no modelo.
6. `update-stack` com o mesmo modelo: **erro esperado**, porque o update não resolve o drift sozinho.

**Tarefa 4: exclusão que falha e desafio**
1. `delete-stack`; acompanhar com `describe-stack-resources` (quase tudo `DELETE_COMPLETE`, mas o bucket `DELETE_FAILED`). `describe-stacks` mostra `DELETE_FAILED` e o motivo (`MyBucket` não foi excluído): o CloudFormation não apaga bucket com objetos.
2. **Desafio:** excluir a pilha **mantendo o bucket e o arquivo**, só pela CLI. Pistas: usar a opção de reter recursos do `delete-stack` e descobrir o **ID lógico** do bucket (o próprio `MyBucket`) com `describe-stack-resources`. Bônus: `--query` com aspas duplas para devolver só o `LogicalResourceId`. Caminho previsto, a validar: `aws cloudformation delete-stack --stack-name myStack --retain-resources MyBucket` e conferir `DELETE_COMPLETE`.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Apertar Enter no JMESPath.** A página recarrega e perde os dados.
- **Esquecer `--on-failure DO_NOTHING`.** Sem ele o rollback apaga a instância e os logs.
- **Pilha em `ROLLBACK_COMPLETE` não pode ser reutilizada.** Precisa ser excluída antes de recriar com o mesmo nome.
- **Editar a linha errada do modelo.** Conferir com `grep httpd`.
- **Placeholders** (`<public-ip>`, `<driftId>`): trocar pelos valores reais, sem `< >`.
- **Duas sessões SSH.** Manter a da `CLI Host` aberta enquanto usa a do `Web Server`.
- **Detecção de drift demora** alguns segundos; repetir o status.
- **Bucket com objetos impede a exclusão da pilha.** Esvaziar é uma opção, mas o desafio pede para manter os dados.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Como ler eventos, logs e o status da pilha para achar a causa de uma falha.
- `--on-failure DO_NOTHING` preserva os recursos para análise; `WaitCondition` com `-e` garante que o user data rodou sem erros.
- Alterações manuais criam drift; o certo é mudar o modelo e atualizar a pilha.
- `--retain-resources` resolve exclusões que falham sem perder dados importantes.
- JMESPath torna a saída da CLI objetiva.
