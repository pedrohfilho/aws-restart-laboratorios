# Criar um site estático no Amazon S3 com a AWS CLI

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar cada passo e preencher a seção "O que observei".

## Objetivo e ambiente

Usar a AWS CLI, a partir de uma instância EC2 com Amazon Linux, para criar um bucket no Amazon S3, criar um usuário do IAM com acesso total ao S3 e publicar o site de uma cafeteria (Café & Bakery). No fim, criar um script que atualiza o site sempre que um arquivo local mudar. Duração prevista: cerca de 45 minutos.

## Serviços e comandos

| O que | Para que serve |
|---|---|
| Systems Manager Session Manager | Abre um terminal na instância EC2 pelo navegador, sem SSH |
| `aws configure` | Grava as credenciais e a região padrão da AWS CLI |
| `aws s3api create-bucket` | Cria o bucket (o nome precisa ser único no mundo todo) |
| `aws iam create-user` e `create-login-profile` | Cria o usuário `awsS3user` e a senha de acesso ao console |
| `aws iam list-policies` e `attach-user-policy` | Procura a política gerenciada de acesso total ao S3 e anexa ao usuário |
| `aws s3 website` | Liga a hospedagem de site estático e define o `index.html` |
| `aws s3 cp --recursive --acl public-read` | Envia a pasta do site, com leitura pública |
| `aws s3 sync` | Envia só o que mudou (desafio opcional) |
| `vi`, `chmod +x` | Cria e torna executável o script `update-website.sh` |

## Passo a passo previsto

1. **Entrar no terminal da instância.** Iniciar o laboratório, abrir **Details > Show**, copiar o `InstanceSessionUrl` e colar em uma nova aba. Rodar `sudo su -l ec2-user` e `pwd` para trocar para o usuário `ec2-user`.
2. **Configurar a CLI.** `aws configure` e informar a chave de acesso e a chave secreta que aparecem no painel do laboratório, região `us-west-2` e formato `json`.
3. **Criar o bucket.** `aws s3api create-bucket` com `--bucket <nome-unico>`, `--region us-west-2` e `--create-bucket-configuration LocationConstraint=us-west-2`. O retorno é um JSON com o `Location` do bucket.
4. **Criar o usuário do IAM.** `aws iam create-user --user-name awsS3user` e depois o perfil de login com a senha que o laboratório indica. Copiar o ID da conta (12 dígitos), sair do console e entrar de novo como usuário IAM `awsS3user`.
5. **Dar acesso ao S3.** No console do S3 o bucket aparece sem permissão. No terminal, `aws iam list-policies --query "Policies[?contains(PolicyName,'S3')]"` para achar a política de acesso total ao S3 e `aws iam attach-user-policy --policy-arn arn:aws:iam::aws:policy/<politica> --user-name awsS3user`. Atualizar a página do console.
6. **Abrir o bucket ao público.** No bucket, em **Permissões**: desmarcar **Bloquear todo o acesso público** e salvar; em **Propriedade de objeto**, habilitar **ACLs** e confirmar.
7. **Extrair o site.** `cd ~/sysops-activity-files`, `tar xvzf static-website-v2.tar.gz`, `cd static-website` e `ls`. Devem aparecer `index.html` e as pastas `css` e `images`.
8. **Publicar.** `aws s3 website s3://<bucket>/ --index-document index.html`, depois `aws s3 cp <pasta> s3://<bucket>/ --recursive --acl public-read` e `aws s3 ls <bucket>` para conferir. Em **Propriedades**, a hospedagem de site estático fica **Habilitada**; abrir o endpoint do site para ver a página.
9. **Criar o script de atualização.** Achar o comando `aws s3 cp` no `history`, criar `update-website.sh` com `#!/bin/bash` na primeira linha e o `cp` na segunda, e rodar `chmod +x update-website.sh`.
10. **Alterar e republicar.** Editar o `index.html` com `vi` trocando três cores de fundo (`aquamarine` por `gainsboro`, `orange` por `cornsilk`), salvar com `:wq`, rodar `./update-website.sh` e atualizar a página do site.
11. **Desafio opcional.** Trocar `cp` por `sync` no script e comparar: o `sync` envia só o arquivo que mudou, o `cp` reenvia tudo.
12. **Encerrar.** **End Lab** e confirmar.

## Dificuldades prováveis

- **Nome do bucket já usado.** O nome é global; se der erro, acrescentar números ao final.
- **Bucket invisível para o `awsS3user`.** É esperado até a política ser anexada. Atualizar a página depois.
- **Site não abre (erro 403).** Costuma faltar desmarcar o bloqueio de acesso público ou habilitar as ACLs antes do `--acl public-read`.
- **Colar o script no `vi`.** Apertar `i` antes de colar e conferir que `#!/bin/bash` ficou numa linha e o `aws s3 cp` na outra.
- **Placeholders.** Trocar `<nome>` por valores reais, sem os sinais `<` e `>`.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- A AWS CLI permite criar e publicar tudo sem abrir o console, e dá para repetir o processo com um script.
- Um bucket do S3 consegue hospedar um site estático, desde que o acesso público e a página inicial estejam configurados.
- Um usuário novo do IAM começa sem permissão nenhuma; o acesso vem de políticas anexadas.
- `sync` é mais eficiente que `cp` porque só envia o que mudou.
