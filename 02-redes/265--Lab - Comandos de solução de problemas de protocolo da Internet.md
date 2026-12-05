# Comandos de solução de problemas de protocolo da internet

Neste laboratório usei, em uma instância Linux da AWS acessada pelo PuTTY, os comandos que um administrador de rede usa para descobrir onde está o problema quando um cliente relata falha de conexão. Cada comando testa uma camada diferente do modelo OSI, e foi isso que o laboratório mostrou na prática.

## O que eu queria praticar

Executar comandos de diagnóstico de rede e entender em que cenário de cliente cada um ajuda.

## Comandos e camadas

| Camada | Comando | Para que serve |
|---|---|---|
| 3 (rede) | `ping` | Testa se o destino responde e mede o tempo de ida e volta |
| 3 (rede) | `traceroute` | Mostra o caminho até o destino, salto a salto, e onde há perda ou atraso |
| 4 (transporte) | `netstat` | Lista as conexões TCP e as portas em escuta na própria máquina |
| 4 (transporte) | `telnet` | Testa se uma porta específica de um servidor aceita conexão |
| 7 (aplicação) | `curl` | Faz uma requisição HTTP ou HTTPS e mostra a resposta do servidor |

## Conexão

Conectei pelo PuTTY como nos laboratórios anteriores, com o arquivo `.ppk` do laboratório e o usuário `ec2-user`.

## O que executei e o que vi

**ping (camada 3).** Enviei 5 pacotes ao DNS público do Google.

```
ping 8.8.8.8 -c 5
5 packets transmitted, 5 received, 0% packet loss, time 4007ms
rtt min/avg/max/mdev = 5.626/5.681/5.741/0.106 ms
```

Os cinco pacotes voltaram, sem perda, com cerca de 5,7 ms de ida e volta. A opção `-c 5` define quantos pacotes enviar.

**traceroute (camada 3).** `traceroute 8.8.8.8` mostrou 5 saltos até o destino. Os dois primeiros responderam normalmente, o terceiro respondeu só em parte, o quarto veio todo com asteriscos (`* * *`) e o quinto foi o próprio destino (`dns.google`), com cerca de 5,4 ms.

**netstat (camada 4).** `netstat -tp` mostrou uma única conexão TCP no estado `ESTABLISHED`: a minha própria sessão SSH com a instância. Apareceu também o aviso de que, sem ser root, o comando não consegue ler a coluna do programa (`PID/Program name`), que ficou vazia.

**telnet (camada 4).** Instalei com `sudo yum install telnet -y` e executei `telnet www.google.com 80`. A conexão na porta 80 foi estabelecida (`Connected to www.google.com`).

**curl (camada 7).** `curl -vLo /dev/null https://aws.com` mostrou o caminho completo da requisição: `aws.com` respondeu com `302`, apontando para `www.aws.com`, que respondeu `301`, apontando para `aws.amazon.com`, que respondeu `200`. A opção `-L` segue os redirecionamentos, `-v` mostra os detalhes da conexão e `-o /dev/null` descarta o conteúdo da página.

## O que aprendi

- **Asteriscos no traceroute nem sempre significam falha.** O laboratório diz que `* * *` indica um salto com falha, mas no meu teste o quarto salto veio todo com asteriscos e mesmo assim o destino foi alcançado no quinto. Alguns equipamentos no caminho simplesmente não respondem a esse tipo de teste. O que importa é se o destino responde no final.
- **Um erro 400 no telnet também prova que a conexão funciona.** O Google respondeu `400 Bad Request` porque o telnet não envia uma requisição HTTP válida. Mesmo assim, o servidor respondeu, o que confirma que a porta 80 está aberta e que nada a bloqueia. Se estivesse bloqueada, a mensagem seria de conexão recusada ou interrompida.
- **Cada camada ajuda a reduzir o problema.** Quando o `ping` funciona, a rede até o destino está de pé. O `telnet` mostra se a porta específica aceita conexão, e o `curl` mostra se a aplicação responde. Testar na ordem das camadas evita procurar o problema no lugar errado.
- **O `netstat` mostra a visão da própria máquina.** Ele serve para ver quais portas estão em escuta e quais conexões estão ativas, e para desconfiar de uma porta aberta que não deveria estar.
- **O `curl` revela os redirecionamentos.** Um único endereço passou por três respostas antes de chegar na página final.

## O que achei interessante

Foi uma mudança em relação aos laboratórios anteriores. No console da AWS eu trabalho em uma interface com telas e botões, e aqui fiz tudo pela linha de comando, vendo o que acontece em cada camada. Achei interessante enxergar a rede de uma forma mais ampla, saindo da interface.