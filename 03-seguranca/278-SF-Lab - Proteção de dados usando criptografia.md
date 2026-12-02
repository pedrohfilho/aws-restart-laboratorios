# Proteção de dados com criptografia (AWS KMS e AWS Encryption CLI)

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Criar uma chave de criptografia no AWS KMS, instalar a AWS Encryption CLI em uma instância EC2 chamada `File Server` e usar a chave para criptografar e descriptografar arquivos de texto. O acesso à instância é feito pelo Session Manager (sem SSH). Duração prevista: cerca de 45 minutos.

## Serviços e comandos

| O que | Para que serve |
|---|---|
| AWS KMS | Cria e gerencia chaves de criptografia (simétrica neste lab) |
| EC2 `File Server` + Session Manager | Terminal no navegador, com função do IAM já anexada |
| `aws configure` e `~/.aws/credentials` | Grava região e credenciais temporárias do laboratório |
| `pip3 install aws-encryption-sdk-cli` | Instala a CLI de criptografia |
| `aws-encryption-cli --encrypt` / `--decrypt` | Cifra e decifra arquivos usando a chave do KMS |
| Contexto de criptografia (`purpose=test`) | Metadado que precisa ser o mesmo na decifragem |

## Passo a passo previsto

**Tarefa 1: criar a chave no KMS**
1. No console, abrir **Key Management Service** e **Create a key**.
2. Tipo **Symmetric**; alias `MyKMSKey`; descrição livre.
3. Marcar `voclabs` como administrador da chave e também como usuário da chave.
4. Finalizar, abrir a chave e **copiar o ARN** para um editor de texto.

**Tarefa 2: configurar a instância**
1. No EC2, selecionar `File Server`, **Connect > Session Manager > Connect**.
2. `cd ~` e `aws configure` com `1` e `1` como chaves provisórias, a região indicada no Vocareum e formato padrão.
3. Em **AWS Details > AWS CLI > Show** no Vocareum, copiar o bloco `[default]` (chave, segredo e token de sessão).
4. `vi ~/.aws/credentials`, apagar o conteúdo com `dd` repetido, colar o bloco, salvar com `:wq` e conferir com `cat`.
5. Instalar a CLI com `pip3 install aws-encryption-sdk-cli==4.2.0 aws-encryption-sdk==3.3.0` e ajustar o caminho: `export PATH=$PATH:/home/ssm-user/.local/bin`.

**Tarefa 3: cifrar e decifrar**
1. Criar os arquivos `secret1.txt`, `secret2.txt` e `secret3.txt` e gravar `TOP SECRET 1!!!` no primeiro; conferir com `cat`.
2. `mkdir -p ~/output` e guardar o ARN em uma variável: `keyArn=<ARN da chave>`.
3. Cifrar com `aws-encryption-cli --encrypt`, apontando a entrada, `--wrapping-keys key=$keyArn`, saída de metadados, `--encryption-context purpose=test`, `--commitment-policy require-encrypt-require-decrypt` e saída em `~/output/.`. Sem erro, não há saída; conferir com `echo $?` (deve dar `0`).
4. `ls ~/output` mostra `secret1.txt.encrypted`; `cat` nele exibe texto ilegível (texto cifrado).
5. Decifrar com `aws-encryption-cli --decrypt`, usando o mesmo ARN e o mesmo contexto, `--max-encrypted-data-keys 1` e `--buffer`.
6. `ls ~/output` mostra `secret1.txt.encrypted.decrypted`; `cat` mostra de novo o texto original.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **`command not found: aws-encryption-cli`.** Rodar de novo o `export PATH`, que vale só para a sessão atual.
- **Erro de formato `key=value`.** A variável `keyArn` está vazia (sessão nova); defini-la de novo e conferir com `echo $keyArn`.
- **`ExpiredToken`, `AccessDenied` ou `UnrecognizedClientException`.** As credenciais do laboratório expiraram; copiar um bloco novo do AWS Details para o arquivo de credenciais.
- **Colar no `vi` e no Session Manager.** Usar `Ctrl+Shift+V` e entrar no modo de inserção quando necessário.
- **Saída diferente de zero em `echo $?`.** Ler a mensagem do comando anterior antes de repetir.
- **Contexto de criptografia diferente na decifragem.** Precisa ser igual ao usado ao cifrar (`purpose=test`).

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Criptografia simétrica usa a mesma chave para cifrar e decifrar; a assimétrica usa um par de chaves pública e privada.
- O KMS guarda a chave e controla quem pode administrá-la e usá-la.
- Texto cifrado fica ilegível até ser decifrado com a chave certa.
- O contexto de criptografia é uma boa prática: é verificado na decifragem.
- Credenciais temporárias expiram, e variáveis de sessão se perdem ao reconectar.
