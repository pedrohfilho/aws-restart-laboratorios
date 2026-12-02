# Gerenciar o armazenamento: snapshots automáticos do EBS e sincronização com o S3

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Usar a AWS CLI para criar e manter **snapshots** de um volume EBS (com agendamento por `cron` e um script Python que mantém só os dois mais recentes) e, no desafio, **sincronizar uma pasta com um bucket S3 com versionamento** e recuperar um arquivo apagado. O ambiente tem uma VPC com duas instâncias: `Command Host` (administra os recursos) e `Processor` (de onde sai o volume e onde se faz o desafio do S3). Duração prevista: cerca de 45 minutos.

## Serviços e comandos

| O que | Para que serve |
|---|---|
| S3 (bucket) | Destino da sincronização |
| Perfil IAM `S3BucketAccess` na `Processor` | Dá permissão à instância para falar com S3 e EBS |
| `aws ec2 describe-instances --query ...` | Descobre o ID do volume e da instância |
| `aws ec2 stop-instances` / `wait instance-stopped` / `start-instances` | Para e inicia a `Processor` |
| `aws ec2 create-snapshot` / `wait snapshot-completed` | Cria o snapshot e espera concluir |
| `crontab` | Agenda um snapshot por minuto (só para o lab) |
| `snapshotter_v2.py` | Remove todos os snapshots, menos os dois mais recentes |
| `aws s3api put-bucket-versioning` | Liga o versionamento do bucket |
| `aws s3 sync` (com `--delete`) | Copia a pasta e remove no S3 o que foi apagado localmente |
| `aws s3api list-object-versions` / `get-object` | Lista versões e baixa uma versão antiga |

## Passo a passo previsto

**Tarefa 1: recursos**
1. **S3 > Create bucket** com nome único (será o `s3-bucket-name`), região padrão.
2. **EC2 > Instances > Processor > Actions > Security > Modify IAM role:** escolher `S3BucketAccess` e atualizar.

**Tarefa 2: snapshots**
1. **Connect** na `Command Host` por EC2 Instance Connect.
2. Descobrir o `VolumeId` e o `InstanceId` da `Processor` com `describe-instances` e `--query`.
3. Parar a instância (`stop-instances`), esperar (`wait instance-stopped`), criar o snapshot (`create-snapshot --volume-id <id>`), esperar (`wait snapshot-completed --snapshot-id <id>`) e iniciar de novo (`start-instances`).
4. **Agendar:** `echo "* * * * * aws ec2 create-snapshot --volume-id <id> ..." > cronjob` e `crontab cronjob`. Esperar 1 a 2 minutos e conferir com `describe-snapshots --filters "Name=volume-id,Values=<id>"`; repetir depois de alguns minutos.
5. **Reter só dois:** parar o cron com `crontab -r`; ler o script com `more /home/ec2-user/snapshotter_v2.py`; listar os IDs de snapshots; rodar `python3.8 snapshotter_v2.py` (mostra os apagados) e listar de novo: restam só dois.

**Tarefa 3 (desafio): sincronizar com o S3** (na `Processor`, por Instance Connect)
1. `wget` do `files.zip` (endereço fornecido no laboratório) e `unzip files.zip` (três arquivos de texto).
2. Ativar o versionamento: `aws s3api put-bucket-versioning --bucket <bucket> --versioning-configuration Status=Enabled`.
3. `aws s3 sync files s3://<bucket>/files/`: três arquivos enviados; conferir com `aws s3 ls`.
4. Apagar localmente `files/file1.txt` e rodar `aws s3 sync files s3://<bucket>/files/ --delete`: o arquivo some do S3.
5. `aws s3api list-object-versions --bucket <bucket> --prefix files/file1.txt`: ver `DeleteMarkers` e `Versions`; anotar o `VersionId`.
6. Recuperar: `aws s3api get-object --bucket <bucket> --key files/file1.txt --version-id <id> files/file1.txt`; `ls files` mostra os três arquivos.
7. `aws s3 sync files s3://<bucket>/files/` envia de volta; confirmar com `aws s3 ls`.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Perfil IAM esquecido** na `Processor`: o `sync` falha por falta de permissão.
- **Placeholders** (`VOLUME-ID`, `INSTANCE-ID`, `SNAPSHOT-ID`, `S3-BUCKET-NAME`, `VERSION-ID`): trocar todos.
- **Cron roda em segundo plano.** Lembrar de `crontab -r`, ou geram-se snapshots demais.
- **Snapshots ainda `pending`** ao rodar o script: esperar.
- **Versionamento depois do primeiro envio.** Ative antes do `sync`; senão não há versão para recuperar.
- **`--delete` apaga no S3** o que não existe localmente; usar com cuidado.
- **Parar a instância** para o primeiro snapshot (consistência) e depois iniciar de novo.
- **Nome do bucket** deve ser único; não publicar o nome real.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Como automatizar backups com a CLI, `cron` e um script de retenção.
- Snapshots são incrementais e guardados no S3.
- `aws s3 sync` copia só o que mudou; com `--delete` espelha apagamentos.
- Com o versionamento ligado, um arquivo apagado pode ser recuperado por `list-object-versions` e `get-object`.
