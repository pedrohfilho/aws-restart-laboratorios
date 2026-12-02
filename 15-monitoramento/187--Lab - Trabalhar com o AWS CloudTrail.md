# Trabalhar com o AWS CloudTrail: descobrir quem invadiu o site do café

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Cenário de investigação: o site do Café foi alterado e alguém abriu a porta SSH para o mundo no grupo de segurança. Faço o papel de analista: criar uma **trilha do CloudTrail**, descobrir **quem**, **quando**, **de onde** e **como** invadiu (por `grep`, pela CLI e pelo **Athena**) e depois corrigir tudo (usuário do sistema, SSH, site e usuário IAM). O ambiente tem a instância `Cafe Web Server` (grupo `WebSecurityGroup`). Duração prevista: cerca de 75 minutos.

## Serviços e comandos

| O que | Para que serve |
|---|---|
| AWS CloudTrail (trilha `monitor`) | Registra as ações feitas na conta, em arquivos no S3 |
| S3 `monitoring####` + chave KMS | Guarda os logs (nome com 4 números aleatórios) |
| `grep`, `python -m json.tool` | Lê e filtra os logs JSON |
| `aws cloudtrail lookup-events` | Procura eventos por atributo (nome do evento, tipo de recurso etc.) |
| Amazon Athena | Consulta os logs com SQL (`cloudtrail_logs_monitoring####`) |
| `sudo aureport --auth`, `who`, `userdel`, `kill -9` | Investiga e remove o usuário do sistema operacional |
| `/etc/ssh/sshd_config` | Configuração do SSH (autenticação por senha) |
| IAM | Remover o usuário `chaos` |

## Passo a passo previsto

**Tarefa 1: abrir SSH só para mim e ver o site normal**
1. **EC2 > Instances > Cafe Web Server > Security >** grupo de segurança: só há regra HTTP (80).
2. **Edit inbound rules > Add rule:** tipo **SSH**, porta 22, origem **My IP** (conferir que termina em `/32`, nunca `0.0.0.0/0`); salvar.
3. Abrir `http://<IP-público>/cafe/`: o site está normal (fotos de padaria).

**Tarefa 2: criar a trilha e ver o site invadido**
1. **CloudTrail > Trails > Create trail:** nome **exatamente `monitor`**, novo bucket S3 `monitoring` + 4 números, alias KMS com minhas iniciais + `-KMS`. Avançar e criar.
2. Atualizar o site (esperar cerca de 1 minuto; usar Shift + atualizar para ignorar cache): ele foi alterado. No grupo de segurança há uma regra a mais: **SSH aberto para `0.0.0.0/0`**.

**Tarefa 3: investigar com `grep` e CLI**
1. Conectar ao servidor por SSH (Windows: PuTTY com `.ppk`; macOS/Linux: `chmod 400 labsuser.pem` e `ssh -i labsuser.pem ec2-user@<ip>`).
2. `mkdir ctraillogs`, `cd ctraillogs`, `aws s3 ls` (nome do bucket) e `aws s3 cp s3://<bucket>/ . --recursive`. Os logs chegam a cada 5 minutos; se vier vazio, esperar.
3. Entrar na subpasta `AWSLogs/<conta>/CloudTrail/<região>/aaaa/mm/dd`, `gunzip *.gz`, ler com `cat <arquivo> | python -m json.tool` (campos como `eventName`, `eventSource`, `sourceIPAddress`, `userIdentity`).
4. Loops com `grep sourceIPAddress` e `grep eventName` para filtrar.
5. `aws cloudtrail lookup-events` por `EventName=ConsoleLogin` (sem logins suspeitos) e por `ResourceType=AWS::EC2::SecurityGroup`; achar o ID do grupo de segurança da instância e filtrar com `grep $sgId`.

**Tarefa 4: investigar com o Athena**
1. **CloudTrail > Event history > Create Athena table**, escolhendo o bucket `monitoring####`; conferir o `CREATE TABLE` (uma coluna por campo do log; `useridentity` é struct, `resources` é array).
2. **Athena > Query editor:** em **Settings > Manage**, definir o local de resultados `s3://monitoring####/results/`.
3. `SELECT * FROM cloudtrail_logs_monitoring#### LIMIT 5`, depois selecionar só `useridentity.userName, eventtime, eventsource, eventname, requestparameters`.
4. **Desafio:** achar com SQL (por exemplo, `WHERE eventsource = 'ec2.amazonaws.com'` e `eventname LIKE '%Security%'`, sem `LIMIT`) o evento que abriu a porta 22. Dica: uma consulta com `DISTINCT` por usuário, ação e origem dos últimos dias. Preciso identificar: o **nome do usuário**, o **horário exato**, o **IP de origem** e o **método** (console ou programático).

**Tarefa 5: corrigir**
1. **Usuários do SO:** `sudo aureport --auth` mostra o login de `chaos-user`; `who` mostra que ainda está conectado. `sudo userdel -r chaos-user` falha enquanto o processo existe e informa o número do processo; `sudo kill -9 <número>`; `who` de novo; repetir `userdel -r` (agora funciona). Conferir outros usuários com `sudo cat /etc/passwd | grep -v nologin`.
2. **SSH:** `sudo ls -l /etc/ssh/sshd_config` (modificado hoje); abrir com `sudo vi` e `:set number`; **comentar** a linha `PasswordAuthentication yes` e **descomentar** `PasswordAuthentication no`; `sudo service sshd restart`.
3. No grupo de segurança, **apagar a regra SSH de `0.0.0.0/0`** (a do invasor) e salvar.
4. **Site:** `cd /var/www/html/cafe/images/`, `ls -l`; restaurar com `sudo mv Coffee-and-Pastries.backup Coffee-and-Pastries.jpg` e atualizar o navegador.
5. **IAM > Users:** marcar o usuário `chaos`, **Delete** e confirmar digitando o nome.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Nome da trilha diferente de `monitor`.** O lab só funciona com esse nome.
- **Logs ainda não chegaram.** A entrega ao S3 leva até 5 minutos; não avançar sem pelo menos um arquivo.
- **Regra SSH aberta ao mundo.** Ao criar a minha, usar **My IP** (`/32`), nunca `0.0.0.0/0`.
- **Site em cache.** Shift + atualizar.
- **Resultados do Athena sem local definido.** Configurar o local de saída antes da primeira consulta.
- **Placeholders** (`<monitoring####>`, `<public-ip>`, `ProcNum`): trocar pelos valores reais.
- **`userdel` falha** enquanto o usuário estiver conectado: derrubar o processo primeiro.
- **Edição do `sshd_config` no `vi`.** Usar `a` para editar, `Esc` e `:wq` para salvar.
- **Não publicar** nomes de bucket, IPs reais, chaves nem dados da investigação.

## O que observei

_(preencher ao executar; anotar usuário, horário, IP e método da invasão)_

## O que aprendi (previsto)

- O CloudTrail é o registro de auditoria da conta: quem fez o quê, quando e de onde.
- Logs podem ser analisados na linha de comando, mas o Athena (SQL sobre o S3) escala muito melhor.
- Resposta a incidente: identificar, conter (expulsar o usuário, fechar a porta), erradicar (remover contas, corrigir configurações) e restaurar o serviço.
- Autenticação por chave (sem senha) e regras de grupo de segurança restritas ao meu IP reduzem o risco.
