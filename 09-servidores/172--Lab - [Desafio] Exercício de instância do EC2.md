# Desafio: servidor web em uma instância EC2 com VPC própria

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Laboratório de desafio, só com objetivos de alto nível. Criar do zero a rede (VPC, sub-rede, internet gateway, rota), lançar uma instância Amazon Linux com servidor web Apache, conectar por EC2 Instance Connect e publicar uma página HTML com o meu nome. O ambiente cria uma conta nova, sem recursos prontos. **A entrega é feita com duas capturas de tela.** Duração prevista: cerca de 45 minutos.

## Requisitos do desafio

| Item | Exigência |
|---|---|
| AMI e tipo | Amazon Linux, `t3` menor que `medium` (por exemplo `t3.micro`) |
| Rede | Nova VPC e nova sub-rede, com IPv4 público atribuído automaticamente |
| User data | Instalar e iniciar o `httpd`; dar permissão de escrita em `/var/www/html` |
| Disco | Volume raiz gp2 |
| Acesso | SSH liberado e conexão por EC2 Instance Connect |
| Entrega 1 | Captura do **log do sistema** da instância mostrando a instalação do `httpd` |
| Entrega 2 | Captura do navegador mostrando `projects.html` |

## Passo a passo previsto

1. **VPC:** criar uma VPC (por exemplo `10.0.0.0/16`) e uma **sub-rede pública** dentro dela; habilitar a atribuição automática de IPv4 público na sub-rede.
2. **Saída para a internet:** criar um **internet gateway**, anexar à VPC; na **tabela de rotas** da sub-rede, adicionar `0.0.0.0/0` apontando para o gateway.
3. **Grupo de segurança:** novo, com entrada **SSH (22)** e **HTTP (80)**.
4. **Lançar a instância:** AMI Amazon Linux, `t3.micro`, a VPC e a sub-rede criadas, IP público habilitado, volume gp2. Em **Advanced details > User data**, um script que instala e inicia o Apache e dá permissão de escrita em `/var/www/html` (`yum install -y httpd`, `systemctl enable --now httpd`, `chmod` na pasta).
5. **Captura 1:** **Actions > Monitor and troubleshoot > Get system log** e capturar a parte em que o `httpd` é instalado.
6. **Conectar:** **Connect > EC2 Instance Connect**.
7. **Publicar a página:** criar `projects.html` com o HTML do enunciado (trocando `YOUR-NAME` pelo meu nome) em `/var/www/html`. Como a pasta pertence ao root, usar `sudo` ao copiar/criar o arquivo.
8. **Captura 2:** abrir `http://<IPv4-publico>/projects.html` no navegador e capturar a página.
9. **End Lab** e confirmar.

## Dificuldades prováveis

- **Sem rota para a internet.** Esquecer o internet gateway ou a rota `0.0.0.0/0` deixa a instância inalcançável. É a dica principal do laboratório.
- **Grupo de segurança sem SSH ou HTTP.** O Instance Connect e o navegador falham.
- **IP público não atribuído.** Habilitar na sub-rede ou na criação da instância.
- **`httpd` não instalado.** Conferir o script de user data e o log do sistema (pode levar alguns minutos).
- **Permissão negada ao salvar o arquivo.** Usar `sudo` (por exemplo `sudo vi` ou `sudo tee`) ou ajustar a permissão da pasta.
- **Endereço no navegador.** Usar `http://` (não `https://`) e o caminho `/projects.html`.
- **EC2 Instance Connect só funciona com SSH liberado** para os endereços do serviço.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Como uma instância pública depende de rede completa: VPC, sub-rede, gateway, rota e grupo de segurança.
- User data automatiza a instalação do servidor.
- O log do sistema da instância é uma ferramenta de diagnóstico.
- Montar a infraestrutura sem roteiro passo a passo exige entender cada peça.
