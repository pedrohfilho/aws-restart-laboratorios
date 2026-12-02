# Trabalhar com o Amazon EBS: volume, montagem, snapshot e restauração

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Praticar o armazenamento em bloco da AWS: criar um volume EBS, anexá-lo a uma instância EC2, criar e montar um sistema de arquivos, gerar um **snapshot** (backup) e restaurá-lo em um volume novo. O ambiente tem uma instância EC2 chamada `Lab` com disco raiz de 8 GiB. Duração prevista: cerca de 45 minutos.

## Serviços e comandos

| O que | Para que serve |
|---|---|
| Amazon EBS (volume gp2) | Disco de bloco ligado a uma instância, na mesma zona de disponibilidade |
| Snapshot | Cópia de um volume guardada no S3 (só blocos usados) |
| EC2 Instance Connect | Terminal na instância `Lab` |
| `df -h` | Mostra discos e espaço |
| `sudo mkfs -t ext3 /dev/sdb` | Cria o sistema de arquivos no volume novo |
| `sudo mkdir` e `sudo mount` | Cria o ponto de montagem e monta o volume |
| `/etc/fstab` | Registra a montagem permanente (sobrevive ao reinício) |

## Passo a passo previsto

**Tarefa 1: criar o volume**
1. **EC2 > Instances**: anotar a zona de disponibilidade da instância `Lab` (por exemplo `us-west-2a`).
2. **Elastic Block Store > Volumes > Create volume:** tipo **gp2**, **1 GiB**, **mesma zona** da instância, tag `Name = My Volume`.
3. Atualizar até o estado ficar **Available**.

**Tarefa 2: anexar**
1. Selecionar `My Volume`, **Actions > Attach volume**, instância `Lab`, dispositivo `/dev/sdb`.
2. O estado passa a **In-use**.

**Tarefa 3: conectar**
1. **Instances > Lab > Connect > EC2 Instance Connect > Connect**.

**Tarefa 4: criar e montar o sistema de arquivos**
1. `df -h`: só aparece o disco de 8 GiB.
2. `sudo mkfs -t ext3 /dev/sdb`.
3. `sudo mkdir /mnt/data-store`.
4. `sudo mount /dev/sdb /mnt/data-store` e registrar em `/etc/fstab` com `echo "..." | sudo tee -a /etc/fstab` (a linha mantém a montagem após reiniciar); conferir com `cat /etc/fstab`.
5. `df -h` de novo: surge uma linha para o novo volume (algo como `/dev/nvme1n1`, ~1 GB, montado em `/mnt/data-store`).
6. Criar um arquivo: `sudo sh -c "echo some text has been written > /mnt/data-store/file.txt"` e conferir com `cat`.

**Tarefa 5: snapshot**
1. **Volumes > My Volume > Actions > Create snapshot**, tag `Name = My Snapshot`.
2. **Snapshots:** o status vai de **Pending** a **Completed**.
3. No terminal, apagar o arquivo (`sudo rm /mnt/data-store/file.txt`) e conferir que sumiu (`ls` mostra "No such file or directory").

**Tarefa 6: restaurar**
1. **Snapshots > My Snapshot > Actions > Create volume from snapshot:** mesma zona, tag `Name = Restored Volume`.
2. Em **Volumes**, selecionar `Restored Volume`, **Attach volume** na instância `Lab`, dispositivo `/dev/sdc`.
3. No terminal: `sudo mkdir /mnt/data-store2` e `sudo mount /dev/sdc /mnt/data-store2`.
4. `ls /mnt/data-store2/file.txt` deve mostrar o arquivo apagado: a restauração funcionou.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Zona de disponibilidade diferente.** O volume só anexa à instância se estiver na mesma zona.
- **Nome do dispositivo.** No Linux moderno o disco `/dev/sdb` aparece como `/dev/nvme1n1`; os comandos do lab usam o nome do console, mas o `df -h` mostra o nome interno.
- **Terminal sem resposta.** Atualizar a página ou conectar de novo.
- **Esquecer o `sudo`** nos comandos de formatação, montagem e escrita.
- **Formatar o volume restaurado.** Não formatar! `mkfs` apagaria os dados; só montar.
- **Limite de tamanho.** O ambiente restringe volumes grandes.
- **Snapshot ainda `Pending`** ao tentar restaurar; esperar `Completed`.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Volumes EBS são discos persistentes ligados a uma zona; não são o mesmo que o armazenamento temporário da instância.
- Para usar um volume novo é preciso criar o sistema de arquivos e montá-lo (e registrar no `fstab` para persistir).
- Snapshots servem como backup, clonagem e restauração; podem ser copiados entre regiões e compartilhados.
- Restaurar de snapshot cria um volume novo, que pode mudar tipo, tamanho ou zona.
