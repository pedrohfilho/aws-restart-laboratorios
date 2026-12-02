# Desafio: função Lambda que conta palavras de um arquivo no S3 e avisa por e-mail

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Laboratório de desafio, só com objetivos. Criar uma função Lambda em Python que, ao receber um arquivo de texto no S3, conta as palavras e envia o resultado por e-mail com o SNS. O ambiente cria uma conta nova; não é permitido criar funções do IAM, então usa-se a função pronta `LambdaAccessRole`. **A entrega é o e-mail recebido em um dos testes e uma captura da função Lambda.** Duração prevista: cerca de 90 minutos.

## Requisitos do desafio

| Item | Exigência |
|---|---|
| Função | Lambda em Python, criada pelo console |
| Gatilho | Upload de arquivo de texto em um bucket S3 |
| Notificação | Tópico SNS com e-mail (SMS é opcional) |
| Mensagem | `The word count in the <nome-do-arquivo> file is nnn.` |
| Assunto do e-mail | `Word Count Result` |
| Região | Tudo na mesma região |
| Função IAM | `LambdaAccessRole` (permissões de logs, SNS, S3 e CloudWatch) |

## Passo a passo previsto

1. **SNS:** criar um tópico padrão (por exemplo `WordCountTopic`), uma assinatura por e-mail com um endereço meu e **confirmar a assinatura** pelo e-mail. Copiar o ARN do tópico.
2. **S3:** criar um bucket (nome único) na mesma região.
3. **Lambda:** criar a função (runtime Python), escolhendo **usar uma função existente** (`LambdaAccessRole`). Um esboço do código, a validar:
   ```python
   import boto3

   s3 = boto3.client("s3")
   sns = boto3.client("sns")
   TOPIC_ARN = "<arn-do-topico>"

   def lambda_handler(event, context):
       for r in event["Records"]:
           bucket = r["s3"]["bucket"]["name"]
           key = r["s3"]["object"]["key"]
           texto = s3.get_object(Bucket=bucket, Key=key)["Body"].read().decode("utf-8")
           total = len(texto.split())
           sns.publish(
               TopicArn=TOPIC_ARN,
               Subject="Word Count Result",
               Message=f"The word count in the {key} file is {total}.",
           )
       return {"statusCode": 200}
   ```
   Ao implantar, trocar o ARN do tópico pelo real (sem `<` e `>`).
4. **Gatilho:** na função, **Add trigger > S3**, escolher o bucket e o evento de criação de objetos (**All object create events**), com sufixo `.txt` se quiser.
5. **Testar:** enviar alguns `.txt` com quantidades diferentes de palavras ao bucket; conferir o e-mail e os logs no CloudWatch.
6. **Entrega:** encaminhar um e-mail de teste e uma captura da função ao instrutor.
7. **End Lab** e confirmar.

## Dificuldades prováveis

- **Assinatura não confirmada.** Sem confirmar, o e-mail não chega.
- **Regiões diferentes** entre bucket, Lambda e SNS: o gatilho não aparece ou o publish falha.
- **Tentar criar função IAM.** O lab bloqueia; escolher `LambdaAccessRole` ao criar a Lambda.
- **Nome de arquivo com espaço ou acento no evento do S3.** A chave vem codificada na URL; para nomes simples não importa, mas vale decodificar (`urllib.parse.unquote_plus`) se aparecer erro.
- **Arquivo que não é texto UTF-8.** `decode` pode falhar; testar com `.txt` simples.
- **Loop de disparos.** O gatilho é só de criação de objetos; não gravar resultados no mesmo bucket.
- **Diagnóstico.** Ver os logs da função no CloudWatch (`/aws/lambda/<nome>`).

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Computação sem servidor: a função só roda quando o evento acontece.
- Arquitetura orientada a eventos: S3 dispara Lambda, que publica no SNS.
- Como o evento do S3 chega à função (bucket e chave do objeto).
- O uso de funções do IAM existentes quando não se pode criar novas.
