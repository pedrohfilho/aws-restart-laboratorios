# Gerenciar recursos com marcação (tags): consultas com JMESPath, parar por tag e terminar o que não segue a regra

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Usar **tags** (marcações) para achar, alterar, parar e iniciar instâncias EC2 em lote pela AWS CLI, e no desafio **terminar instâncias que não têm a tag `Environment`** ("tag ou termina"). O ambiente tem uma `Lab VPC` (sub-redes pública e privada), a instância `CommandHost` (CLI já instalada e configurada) e 8 instâncias Linux nas sub-redes privadas com três tags: `Project` (`ERPSystem` ou `Experiment1`), `Version` (todas `1.0`) e `Environment` (`development`, `staging` ou `production`). Duração prevista: cerca de 45 minutos.

## Serviços e comandos

| O que | Para que serve |
|---|---|
| SSH (PuTTY com `.ppk` ou `ssh -i labsuser.pem ec2-user@<ip>`) | Entrar na `CommandHost` |
| `aws ec2 describe-instances --filter "Name=tag:Project,Values=ERPSystem"` | Filtra instâncias por tag |
| `--query` (JMESPath) com `{ID:..., AZ:..., Project:Tags[?Key==...]}` | Formata a saída: escolhe campos e valores de tags |
| `--output text` | Saída simples, fácil de reaproveitar em scripts |
| `aws ec2 create-tags` | Cria ou sobrescreve tags |
| `change-resource-tags.sh` | Script que muda `Version` para `1.1` nas instâncias de desenvolvimento do `ERPSystem` |
| `stopinator.php -t"Project=ERPSystem;Environment=development"` (e `-s`) | Para (e inicia, com `-s`) instâncias por tag, em todas as regiões |
| `terminate-instances.php -region ... -subnetid ...` | Termina instâncias da sub-rede sem a tag `Environment` |
| `aws ec2 terminate-instances` | Equivalente da CLI para terminar |

## Passo a passo previsto

**Tarefa 1: achar instâncias por tag e mudar a versão**
1. Conectar por SSH à `CommandHost` (Windows: baixar o `.ppk` em **Details > Show** e usar o PuTTY; macOS/Linux: baixar o `.pem`, `chmod 400` e `ssh -i`). Responder `yes` na primeira conexão.
2. `describe-instances` com filtro `Project=ERPSystem`: sai muita informação (sete instâncias).
3. Reduzir a saída com `--query`: primeiro só o `InstanceId`, depois um objeto com `ID` e `AZ`, depois incluindo o valor da tag `Project` (`Tags[?Key==...] | [0].Value`), depois `Environment` e `Version`.
4. Acrescentar um segundo filtro `Environment=development`: aparecem só duas instâncias.
5. Abrir o script (`nano change-resource-tags.sh`): ele pega os IDs de desenvolvimento do `ERPSystem` com `--output text` e roda `create-tags` com `Version=1.1`. Rodar `./change-resource-tags.sh` e conferir com a consulta anterior que só as duas de desenvolvimento mudaram.

**Tarefa 2: parar e iniciar por tag**
1. `cd aws-tools` e ler o `stopinator.php` (`-t` = tags no formato `nome=valor;nome=valor`; `-s` inicia em vez de parar; sem `-t` pararia todas as instâncias em execução da conta).
2. `./stopinator.php -t"Project=ERPSystem;Environment=development"`: a saída lista as regiões e as duas instâncias identificadas.
3. No **EC2 > Instances**, conferir que as duas estão paradas (ou parando).
4. Reiniciar com o mesmo comando mais `-s` e conferir no console.

**Tarefa 3 (desafio): terminar instâncias sem a tag `Environment`**
1. Ideia da solução: listar as instâncias que têm a tag `Environment`, comparar com todas as da sub-rede privada e terminar as que sobram.
2. Ler `terminate-instances.php` (parâmetros `region` e `subnetid`; um bloco acha as instâncias com a tag; outro compara e monta a lista; o último chama `terminateInstances`).
3. Preparar o teste: no console, em duas instâncias da sub-rede privada, **Tags > Manage tags**, remover a tag `Environment` e salvar.
4. Obter a zona de disponibilidade (sem a última letra = região) e o ID da sub-rede de uma instância.
5. Rodar `./terminate-instances.php -region <região> -subnetid <subnet-id>`: aparecem as linhas `Checking i-...`, depois `Terminating instances...` e `Instances terminated.`
6. Caminho alternativo só com a CLI (a validar): `describe-instances` filtrando por `tag-key`, comparar com a lista completa e passar as instâncias restantes a `aws ec2 terminate-instances`.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Aspas e crases no `--query`.** `Tags[?Key==`Project`]` leva crases; colar com cuidado.
- **Quebras de linha ao colar o comando.** O comando deve ficar em uma linha.
- **Sem `-t` o `stopinator` para tudo.** Sempre informar as tags.
- **Terminar é irreversível.** Conferir os IDs antes; no teste, remover a tag só de duas instâncias.
- **Região sem a letra da zona.** `us-west-2a` → `us-west-2`.
- **Placeholders** (`<public-ip>`, `<region>`, `<subnet-id>`): trocar sem os `< >`.
- **Instâncias paradas** demoram um pouco para aparecer no console.
- **Não publicar** IPs nem IDs de instâncias reais.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Tags permitem agrupar, localizar e operar recursos em lote (por projeto, ambiente, versão).
- A consulta `--query` (JMESPath) deixa a saída da CLI legível e programável.
- Parar ambientes de desenvolvimento fora do expediente reduz custos.
- Políticas "tag ou termina" ajudam na governança, mas exigem cuidado porque encerrar é definitivo.
