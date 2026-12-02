# Solucionar problemas na criação de uma instância EC2 (script da CLI e site Café)

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Rodar um script de shell que lança uma instância EC2 com pilha **LAMP** (Linux, Apache, MariaDB, PHP) para o site Café, **encontrar e corrigir dois erros propositais** no script e nas configurações, e validar o site. O ambiente tem uma instância `CLI Host` (de onde se roda a CLI) e uma VPC `Cafe VPC`. Duração prevista: cerca de 45 minutos.

## Serviços e comandos

| O que | Para que serve |
|---|---|
| EC2 Instance Connect | Terminal no navegador |
| `aws configure` | Configura a CLI com chave, segredo, região do laboratório e `json` |
| `create-lamp-instance-v2.sh` | Script que acha a VPC, sub-rede, chave e AMI e cria grupo de segurança e instância |
| `create-lamp-instance-userdata-v2.txt` | User data que instala Apache, PHP, MariaDB e o site |
| `nmap -Pn <ip>` | Varre as portas abertas de um IP (diagnóstico) |
| `/var/log/cloud-init-output.log` | Log do user data |

## Passo a passo previsto

**Tarefa 1 e 2: conectar e configurar**
1. **EC2 > Instances**, selecionar `CLI Host`, **Connect > EC2 Instance Connect**.
2. `aws configure` com a chave e o segredo (Vocareum **Details > Show**), a região `LabRegion` e `json`.

**Tarefa 3: o script**
1. `cd ~/sysops-activity-files/starters` e fazer backup: `cp create-lamp-instance-v2.sh create-lamp-instance.backup`.
2. Ler o script (por exemplo `view create-lamp-instance-v2.sh`, `:set number`): tipo `t3.small`; procura a `Cafe VPC` em todas as regiões; busca sub-rede, chave e AMI; oferece apagar recursos de execuções anteriores; cria o grupo de segurança (portas 22 e 80); lança a instância com o user data; espera o IP público. Sair com `:q!`.
3. `cat create-lamp-instance-userdata-v2.txt` para ver a instalação.
4. Rodar `./create-lamp-instance-v2.sh`. **Falha esperada.**

**Problema 1:** erro `InvalidAMIID.NotFound` no `run-instances`.
- Pista do laboratório: a região usada no `run-instances` pode estar errada.
- Hipótese a validar: a AMI foi buscada em uma região e a instância foi lançada em outra (variável de região incorreta). Corrigir o valor no script, rodar de novo e responder `Y` se o script pedir para apagar recursos antigos.
- Depois da correção, a instância é criada, mas a página em `http://<ip-publico>` **ainda não abre**.

**Problema 2:** a instância existe, mas o site não carrega.
- Conectar na nova instância por EC2 Instance Connect.
- Pistas: a porta TCP 80 está aberta? O serviço `httpd` está rodando?
- Na `CLI Host`: `sudo yum install -y nmap` e `nmap -Pn <ip-publico>` para ver quais portas respondem.
- Hipótese a validar: a regra da porta 80 no grupo de segurança está errada ou faltando. Corrigir no grupo de segurança e testar de novo; deve aparecer a mensagem "Hello From Your Web Server!".
- Conferir o user data com `sudo tail -f /var/log/cloud-init-output.log` (sem erros; mensagens de instalação de MariaDB e PHP e "Create Database script completed"). Sair com `Ctrl+C`.

**Tarefa 4: validar o site**
1. Abrir `http://<ip-publico>/cafe` (página inicial do café).
2. **Menu** (`/cafe/menu.php`): escolher sobremesas e **Submit Order**; ver a confirmação.
3. Fazer outro pedido e abrir **Order History**: os dois pedidos aparecem (gravados no banco da instância).

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Misturar regiões.** O script varre todas as regiões; conferir que `run-instances` usa a mesma da VPC e da AMI.
- **Script pede para apagar recursos anteriores.** Responder `Y` a cada nova execução.
- **`<public-ip>` literal.** Trocar pelo IP real, sem `<` e `>`.
- **Colar no Instance Connect.** Pode precisar do menu de contexto (botão direito).
- **Site demora.** O user data leva alguns minutos para instalar tudo; acompanhar o `cloud-init-output.log`.
- **Backup do script.** Fazer antes de editar, para poder comparar.

## O que observei

_(preencher ao executar; anotar os dois problemas reais, o que estava errado e como corrigi)_

## O que aprendi (previsto)

- Método de diagnóstico: ler o erro, achar a linha, testar uma hipótese por vez e rodar de novo.
- `nmap` mostra rapidamente quais portas estão abertas.
- Grupo de segurança e serviço `httpd` são os suspeitos comuns de "site não abre".
- O log do `cloud-init` mostra se o user data rodou direito.
- Fazer backup antes de editar scripts.
