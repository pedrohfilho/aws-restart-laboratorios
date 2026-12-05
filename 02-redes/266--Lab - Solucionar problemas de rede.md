# Solucionar problemas de rede (servidor Apache inacessível)

## Objetivo e ambiente

Atender o chamado de uma cliente que criou um servidor Apache, mas não consegue fazer `ping` nele nem abrir a página pelo navegador. O laboratório traz uma réplica da VPC dela para investigar. Duração prevista: cerca de 1 hora.

## Comandos usados

| Comando | Para que serve |
|---|---|
| `sudo systemctl status httpd.service` | Verifica se o Apache está ativo |
| `sudo systemctl start httpd.service` | Inicia o Apache |
| `ping www.amazon.com` | Testa a saída para a internet |
| `http://<ip-publico>` | Testa o acesso pelo navegador |

## Passo a passo

1. Conectar na instância, ver que o `httpd` está inativo, iniciar e conferir.
2. Testar o endereço no navegador: a página ainda não abre.
3. No console, em **VPC**, conferir item por item:
   - **Sub-redes:** associadas à tabela de rotas certa.
   - **Tabelas de rotas:** rota `0.0.0.0/0` apontando para o gateway de internet.
   - **Gateway de internet:** existe e está anexado à VPC.
   - **Grupo de segurança:** entrada liberada para HTTP (80) e, se for usar, HTTPS (443) e SSH (22).
   - **ACL de rede:** regras de entrada e de saída permitindo o tráfego.
4. Corrigir o que estiver bloqueando e testar de novo até aparecer a página de teste do Apache.

## Pontos de atenção

- Serviço ativo não significa acessível: são problemas separados.
- Se a instância alcança sites externos, gateway e rota provavelmente estão certos, e a suspeita vai para as regras de entrada.
- `ping` usa ICMP, que precisa de regra própria no grupo de segurança.
- A ACL não guarda estado, então a resposta precisa de regra de saída (portas efêmeras).

## O que aprendi

- Investigar de dentro para fora (serviço, grupo de segurança, ACL, rota, gateway) evita chute.
- O tipo de erro no navegador já ajuda: tempo esgotado costuma indicar bloqueio de rede, e conexão recusada indica serviço parado.
