# Configurar uma Amazon VPC (sub-redes, gateways, rotas, bastion e NAT)

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Construir do zero uma rede na AWS: uma VPC com sub-rede pública e privada, internet gateway, NAT gateway e tabelas de rota; lançar um **bastion server** na sub-rede pública; e (desafio opcional) usá-lo para acessar uma instância na sub-rede privada e testar a saída para a internet pelo NAT. Não há recursos pré-criados além da VPC padrão da região. Duração prevista: cerca de 45 minutos.

## Plano de rede

| Recurso | Valor |
|---|---|
| VPC `Lab VPC` | `10.0.0.0/16`, DNS hostnames habilitado |
| `Public Subnet` | `10.0.0.0/24`, primeira zona, IPv4 público automático |
| `Private Subnet` | `10.0.2.0/23` (cobre `10.0.2.x` e `10.0.3.x`), primeira zona |
| Internet gateway `Lab IGW` | Anexado à VPC |
| `Public Route Table` | `0.0.0.0/0` → `Lab IGW`, associada à sub-rede pública |
| `Private Route Table` | Rota local + `0.0.0.0/0` → NAT gateway (renomeada a partir da tabela principal da VPC) |
| NAT gateway `Lab NAT gateway` | Na sub-rede pública, com IP elástico |

## Passo a passo previsto

**Tarefa 1: VPC**
1. **VPC > Your VPCs > Create VPC**: **VPC only**, nome `Lab VPC`, CIDR manual `10.0.0.0/16`, sem IPv6, tenancy padrão.
2. **Actions > Edit VPC settings:** habilitar **DNS hostnames**.

**Tarefa 2: sub-redes**
1. **Subnets > Create subnet**: `Lab VPC`, nome `Public Subnet`, **primeira zona da lista** (não "No preference"), CIDR `10.0.0.0/24`.
2. Selecionar e **Actions > Edit subnet settings:** habilitar atribuição automática de IPv4 público.
3. Repetir para `Private Subnet`, mesma zona, CIDR `10.0.2.0/23` (sem IP público automático).

**Tarefa 3: internet gateway**
1. **Internet gateways > Create:** `Lab IGW`; **Actions > Attach to a VPC** (`Lab VPC`).

**Tarefa 4: tabelas de rota**
1. **Route tables:** a tabela da `Lab VPC` vira `Private Route Table` (editar o nome); a aba **Routes** mostra só a rota local (`10.0.0.0/16`).
2. **Create route table:** `Public Route Table`, `Lab VPC`.
3. **Edit routes > Add route:** destino `0.0.0.0/0`, alvo **Internet Gateway** `Lab IGW`.
4. **Subnet associations > Edit:** marcar `Public Subnet`. Agora ela é de fato pública.

**Tarefa 5: bastion server**
1. **EC2 > Launch instances:** nome `Bastion Server`, Amazon Linux 2023, `t3.micro`, **sem par de chaves**.
2. Rede: `Lab VPC`, `Public Subnet`, IP público habilitado; novo grupo `Bastion Security Group` (descrição `Allow SSH`) com SSH de qualquer lugar.
3. Lançar e seguir (não precisa esperar).

**Tarefa 6: NAT gateway**
1. Buscar **NAT gateways > Create:** nome `Lab NAT gateway`, sub-rede `Public Subnet`, **Allocate Elastic IP**.
2. **Route tables > Private Route Table > Routes > Edit routes:** destino `0.0.0.0/0`, alvo **NAT Gateway** (`nat-...`).

**Desafio opcional: instância privada**
1. Lançar `Private Instance` (Amazon Linux 2023, `t3.micro`, sem chave) em `Lab VPC` / `Private Subnet`; grupo `Private Instance SG` (descrição `Allow SSH from Bastion`) com SSH vindo de `10.0.0.0/16`. Em **User data**, o script do laboratório que ativa login por senha (só para facilitar o lab; não é boa prática).
2. Conectar ao `Bastion Server` por **EC2 Instance Connect**.
3. Copiar o IP privado (`10.0.2.x` ou `10.0.3.x`) da `Private Instance` e, no terminal do bastion, rodar `ssh <IP-privado>`; responder `yes` e informar a senha do laboratório.
4. Testar a saída: `ping -c 3 amazon.com` deve responder, passando pelo NAT gateway.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Zona de disponibilidade.** As duas sub-redes na mesma zona e nunca "No preference".
- **Esquecer a atribuição automática de IP público** na sub-rede pública.
- **Esquecer de associar a tabela pública** à sub-rede: ela só é pública com a rota para o IGW.
- **Escolher a tabela de rota errada.** Identificar pela coluna VPC (`Lab VPC`).
- **NAT gateway na sub-rede errada.** Precisa ficar na **pública**; a rota dele é que vai na tabela **privada**.
- **Alvo `nat-` na rota.** Esperar o NAT ficar `Available` antes de escolher.
- **NAT gateway tem custo por hora.** Encerrar o lab no fim.
- **`ssh` sem usar a senha do lab.** O acesso à instância privada é por senha só neste laboratório.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Uma sub-rede é pública porque a tabela de rota dela aponta para um internet gateway, não pelo nome.
- NAT gateway deixa recursos privados saírem para a internet sem receberem tráfego de entrada.
- Bastion server é um ponto de entrada controlado para acessar a rede privada.
- Planejar blocos CIDR sem sobreposição é parte do projeto de rede.
