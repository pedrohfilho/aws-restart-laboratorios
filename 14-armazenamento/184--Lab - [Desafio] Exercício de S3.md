# Desafio: Amazon S3 (bucket, objeto público e listagem pela CLI)

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Laboratório de desafio, com poucos passos guiados. Criar um bucket S3, enviar um objeto, tentar abri-lo pelo navegador (vai falhar), tornar **só o objeto** público, abrir de novo e listar o conteúdo do bucket pela AWS CLI. O ambiente tem uma instância `CLI Host`. **Há capturas de tela para entregar ao instrutor.** Duração prevista: cerca de 45 minutos.

## Requisitos do desafio

| Etapa | O que fazer |
|---|---|
| 1 | Criar um bucket S3 |
| 2 | Enviar um objeto (por exemplo, uma imagem ou arquivo de texto) |
| 3 | Tentar acessar o objeto pelo navegador (esperado: acesso negado) |
| 4 | Tornar o **objeto** (não o bucket) publicamente acessível |
| 5 | Acessar o objeto pelo navegador (agora abre) |
| 6 | Listar o conteúdo do bucket pela CLI |

## Passo a passo previsto

1. No Vocareum, **Details > Show**: copiar `AccessKey`, `SecretKey` e `PublicIP`.
2. **EC2 > Instances > CLI Host > Connect > EC2 Instance Connect > Connect**.
3. `aws configure` com a chave de acesso, a chave secreta, região `us-west-2` e formato `json`.
4. **Criar o bucket**, por console ou CLI (`aws s3api create-bucket --bucket <nome-unico> --region us-west-2 --create-bucket-configuration LocationConstraint=us-west-2`).
5. **Enviar um objeto**, por console ou CLI (`aws s3 cp arquivo s3://<bucket>/`). 📸 captura.
6. **Tentar abrir** a URL do objeto no navegador: erro de acesso negado. 📸 captura.
7. **Tornar o objeto público.** Caminho previsto, a validar: no bucket, desmarcar o **Bloqueio de acesso público** (ou pelo menos a parte que impede ACL/política) e então liberar o objeto, seja pela **ACL do objeto** (leitura pública, habilitando as ACLs na propriedade de objeto do bucket) ou por uma **política de bucket** limitada ao caminho desse objeto. O requisito é expor o objeto, não o bucket inteiro.
8. **Abrir de novo** a URL do objeto: o conteúdo aparece. 📸 captura.
9. **Listar o bucket:** `aws s3 ls s3://<bucket>/`. 📸 captura.
10. Entregar as capturas ao instrutor.
11. **End Lab** e confirmar.

## Dificuldades prováveis

- **Nome do bucket já existente.** O nome é global; acrescentar números.
- **Acesso ainda negado depois de tornar o objeto público.** Quase sempre é o **Bloqueio de acesso público** ainda ativo, ou ACLs desabilitadas no bucket.
- **Tornar o bucket inteiro público sem querer.** O desafio pede só o objeto.
- **Placeholders** (`<bucket>`, `<nome-unico>`): trocar sem os sinais `<` e `>`.
- **Credenciais.** Não publicar `AccessKey`, `SecretKey` nem o IP.
- **Capturas.** Tirar cada uma no momento certo (erro antes, sucesso depois).

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Buckets e objetos são privados por padrão.
- Tornar público exige liberar o bloqueio de acesso público e dar permissão (ACL ou política) ao objeto.
- Controlar a exposição no menor escopo possível (só o objeto) é boa prática.
- A CLI lista e envia dados do S3 (`aws s3 ls`, `aws s3 cp`).
