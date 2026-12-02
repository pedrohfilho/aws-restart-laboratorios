# Trabalhar com o Amazon S3: compartilhamento seguro de imagens e notificações por e-mail

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Montar um bucket S3 para o café compartilhar imagens de produtos com um usuário externo de uma empresa de mídia (`mediacouser`), com permissões mínimas, e configurar o bucket para **avisar por e-mail** (SNS) sempre que objetos forem criados ou removidos. O usuário `mediacouser` e o grupo `mediaco` já existem; as imagens iniciais estão na `CLI Host`. Duração prevista: cerca de 90 minutos.

## Fluxo da solução

1. A pessoa da empresa de mídia entra no console (ou usa a CLI) como `mediacouser` e envia, troca ou apaga imagens.
2. Quando o S3 detecta a mudança, publica no tópico SNS `s3NotificationTopic`.
3. O administrador, assinante do tópico, recebe o e-mail com os detalhes.

## Serviços e comandos

| O que | Para que serve |
|---|---|
| `aws s3 mb` / `aws s3 sync` / `aws s3 ls` | Cria o bucket `cafe-xxxnnn`, envia as imagens para o prefixo `images/` e confere |
| IAM: grupo `mediaco`, `mediaCoPolicy`, usuário `mediacouser` | Permissões mínimas: listar buckets, listar o primeiro nível, e `Get/Put/DeleteObject` só em `cafe-*/images/*` |
| Chave de acesso do `mediacouser` (CSV) | Credenciais para testar pela CLI |
| SNS `s3NotificationTopic` e sua política de acesso | Recebe publicações do S3 (condição: origem é o bucket) |
| `s3EventNotification.json` | Define eventos `ObjectCreated:*` e `ObjectRemoved:*` com prefixo `images/` |
| `aws s3api put-bucket-notification-configuration` | Liga as notificações ao bucket |
| `put-object`, `get-object`, `delete-object`, `put-object-acl` | Testes de uso e do caso não autorizado |

## Passo a passo previsto

**Tarefa 1: conectar e configurar a CLI**
1. **Details > Show**: copiar `AccessKey` e `SecretKey`.
2. **EC2 > Instances > CLI Host > Connect > EC2 Instance Connect**; `aws configure` (chaves, `us-west-2`, `json`).

**Tarefa 2: criar o bucket**
1. `aws s3 mb s3://cafe-xxxnnn --region us-west-2` (nome começando com `cafe-`, **sem maiúsculas**, único).
2. `aws s3 sync ~/initial-images/ s3://cafe-xxxnnn/images`.
3. `aws s3 ls s3://cafe-xxxnnn/images/ --human-readable --summarize`.

**Tarefa 3: revisar o IAM**
1. **IAM > User groups > mediaco > Permissions:** `IAMUserChangePassword` (trocar a própria senha) e `mediaCoPolicy` com três declarações: ver a lista de buckets, ver o primeiro nível do bucket e agir (`GetObject`, `PutObject`, `DeleteObject`) só em `cafe-*/images/*`.
2. **Users > mediacouser:** conferir as políticas herdadas do grupo.
3. **Security credentials > Create access key** (tipo CLI, marcar a confirmação), **baixar o `.csv`** e copiar o link de login do console.
4. Em **outro navegador ou janela anônima** (sem sair da sessão principal), entrar como `mediacouser` com a senha informada no laboratório.
5. Testar no S3: abrir uma imagem (`Donuts.jpg`) funciona; enviar uma imagem funciona; apagar `Cup-of-Hot-Chocolate.jpg` funciona (digitar `delete`). Na aba **Permissions** do bucket aparece **"Insufficient permissions"**; enviar para a raiz do bucket também falha. Sair.

**Tarefa 4: notificações**
1. Na sessão principal: **SNS > Topics > Create topic**, tipo Standard, nome `s3NotificationTopic`. Copiar o ARN.
2. **Edit > Access policy:** colar uma política que permita ao serviço `s3.amazonaws.com` fazer `SNS:Publish` no tópico, com a condição `ArnLike` apontando para o bucket (trocando os placeholders pelo ARN do tópico e pelo nome do bucket).
3. **Create subscription:** protocolo **Email**, meu e-mail; confirmar a assinatura.
4. Na `CLI Host`: `vi s3EventNotification.json`, com `TopicArn`, eventos `s3:ObjectCreated:*` e `s3:ObjectRemoved:*` e filtro de prefixo `images/`; salvar com `:wq`.
5. `aws s3api put-bucket-notification-configuration --bucket cafe-xxxnnn --notification-configuration file://s3EventNotification.json`.
6. Chega um e-mail de teste ("Event": `s3:TestEvent`).

**Tarefa 5: testar as notificações**
1. `aws configure` de novo com a chave e o segredo do **`mediacouser`** (do CSV baixado); região Enter; formato `json`.
2. `put-object` de `images/Caramel-Delight.jpg` (da pasta `new-images`): e-mail com `ObjectCreated:Put`.
3. `get-object` de `images/Donuts.jpg`: **não gera e-mail** (só criação e remoção geram).
4. `delete-object` de `images/Strawberry-Tarts.jpg`: e-mail com `ObjectRemoved:Delete`.
5. `put-object-acl` tentando deixar `Donuts.jpg` público: **falha com `AccessDenied`** (esperado).

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Maiúsculas no nome do bucket.** Não são permitidas; o nome começa com `cafe-` para casar com a política.
- **Placeholders** (`<cafe-xxxnnn>`, `<ARN of s3NotificationTopic>`): trocar sem os `< >` no JSON da política e da notificação.
- **Sair da sessão principal.** Usar outro navegador ou janela anônima para o `mediacouser`.
- **Baixar o CSV da chave.** A chave secreta só aparece na criação.
- **Notificação não chega.** Conferir a política do tópico (condição do bucket), a confirmação da assinatura e o prefixo `images/`.
- **Credenciais misturadas.** Depois de `aws configure` com o `mediacouser`, os comandos passam a ser dele; para voltar ao usuário do laboratório, reconfigurar.
- **Não publicar** chaves, senhas nem o ID da conta; senha do `mediacouser` vem do laboratório.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Menor privilégio com IAM: grupo e política restringem o usuário externo a um prefixo e a ações específicas.
- Notificações de eventos do S3 via SNS, e a política do tópico que autoriza o S3 a publicar.
- Nem toda operação gera evento: leitura não, criação e remoção sim.
- Testar o caso permitido e o não autorizado prova que a configuração está correta.
