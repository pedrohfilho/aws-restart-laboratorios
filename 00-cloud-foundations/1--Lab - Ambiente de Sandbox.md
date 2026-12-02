# Ambiente de sandbox da AWS

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Este laboratório não tem metas nem passos como os outros. É um ambiente livre para explorar serviços da AWS por conta própria. A recomendação é criar só os recursos necessários para estudar e desligar ou excluir tudo o que não estiver em uso.

## O que o ambiente permite

Os serviços liberados têm limites, e quem passa deles pode ter as instâncias encerradas e a conta bloqueada:

| Serviço | Limite principal |
|---|---|
| Amazon EC2 | Instâncias `t2` e `t3` de `nano` até `medium`; volumes até 100 GB (`gp2`, `gp3`, `sc1`); só On-Demand; no máximo 9 instâncias rodando |
| EC2 Auto Scaling | Mesmas regras do EC2, com grupos de até 6 instâncias |
| Amazon RDS | Aurora, MySQL, PostgreSQL e MariaDB; modelo Dev/Test ou Free tier; classe `db.t3`; sem instância em espera |
| IAM | Somente leitura; não dá para criar usuários, grupos, políticas nem funções. Usar a `LabRole` |
| S3, Lambda, DynamoDB, CloudFormation, CloudWatch, SNS, SQS, ECS, EKS, SageMaker, entre outros | Liberados, sempre usando a `LabRole` quando for preciso uma função |
| KMS | Somente leitura |

## Passo a passo previsto

1. Escolher **Start Lab** e esperar o status ficar `ready`. Para ganhar tempo, escolher **Start Lab** de novo reinicia o cronômetro.
2. Escolher **AWS** para abrir o console em outra aba; o login é automático. Se a aba não abrir, permitir pop-ups.
3. Não mudar a região do laboratório.
4. Se criar uma instância EC2, gerar o par de chaves (`.pem`) na hora de lançar e baixar o arquivo. Para conectar por SSH:
   - **Windows:** usar o PuTTY, com o arquivo `.ppk`, usuário `ec2-user` e keepalive de 30 segundos.
   - **macOS ou Linux:** `chmod 400 chave.pem` e `ssh -i chave.pem ec2-user@<ip-publico>`.
5. Explorar à vontade. Ao terminar, **End Lab** e confirmar.

## Dificuldades prováveis

- **Tentar criar usuário ou função no IAM.** É bloqueado; usar a `LabRole`.
- **Escolher instância grande demais.** Pode ser encerrada e travar a conta.
- **Esquecer recursos ligados.** O ambiente pede para desligar tudo o que não for usado.
- **Perder o `.pem`.** Ele só pode ser baixado na criação da instância.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Como é o ambiente de prática da AWS e quais limites ele impõe.
- Como conectar em uma instância EC2 por SSH, no Windows e no Linux/macOS.
- Que a `LabRole` é o caminho para dar permissões a serviços dentro do laboratório.
