# Roteamento de failover com o Amazon Route 53

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Configurar o Route 53 para que, se o site da zona de disponibilidade principal parar, o tráfego passe automaticamente para o site da zona secundária. O ambiente traz duas instâncias EC2 com o site Café (`CafeInstance1` na sub-rede pública 1, zona `a`, e `CafeInstance2` na sub-rede pública 2, zona `b`) e uma zona hospedada com um domínio exclusivo para mim. Duração prevista: cerca de 45 minutos.

## Serviços e conceitos

| O que | Para que serve |
|---|---|
| Route 53, verificação de integridade (health check) | Testa o site principal e dispara alarme se falhar |
| SNS (criado junto com a verificação) | Envia e-mail quando o alarme dispara |
| Zona hospedada | Guarda os registros DNS do domínio |
| Registro tipo A | Aponta um nome para um endereço IPv4 |
| Política de roteamento **Failover** (primário e secundário) | Usa o primário enquanto saudável e o secundário se falhar |
| TTL baixo (15 s) | Faz a troca de endereço propagar rápido |

## Passo a passo previsto

**Tarefa 1: conferir os sites**
1. No Vocareum, **Details > Show** e copiar `CafeInstance1IPAddress`, `PrimaryWebSiteURL`, `SecondaryWebsiteURL` e `CafeInstance2IPAddress`.
2. Em **EC2 > Instances**, ver as duas instâncias; abrir cada URL e conferir a seção **Server Information** (zona de disponibilidade diferente em cada uma).
3. Em um dos sites, abrir **Menu**, escolher um item e **Submit Order** para ver a confirmação.

**Tarefa 2: verificação de integridade**
1. **Route 53 > Health checks > Create health check**: nome `Primary-Website-Health`, monitorar **Endpoint** por **IP address** (IP da `CafeInstance1`), caminho `cafe`.
2. Em **Advanced configuration:** intervalo **Fast (10 seconds)** e limite de falhas `2`.
3. Alarme: **Yes**, novo tópico SNS `Primary-Website-Health` e um e-mail meu.
4. **Create health check**; esperar ficar **Healthy** (até 1 minuto) e ver a aba **Monitoring**.
5. Confirmar a assinatura pelo link no e-mail da AWS.

**Tarefa 3: registros DNS**
1. **Hosted zones** e abrir o domínio da conta (já traz os registros NS e SOA; não mexer neles).
2. **Create record** primário: nome `www`, tipo **A**, valor = IP da `CafeInstance1`, TTL `15`, política **Failover**, tipo **Primary**, health check `Primary-Website-Health`, ID `FailoverPrimary`.
3. **Create record** secundário: nome `www`, tipo **A**, valor = IP da `CafeInstance2`, TTL `15`, política **Failover**, tipo **Secondary**, sem health check, ID `FailoverSecondary`.

**Tarefa 4: verificar a resolução**
1. Copiar o nome de um dos registros A e abrir `http://www.<dominio>/cafe/` em outra aba. O **Server Information** deve mostrar a zona principal.

**Tarefa 5: testar o failover**
1. **EC2 > Instances**, parar a `CafeInstance1` (**Instance state > Stop instance**).
2. **Route 53 > Health checks > Primary-Website-Health > Monitoring**; esperar o status **Unhealthy** (alguns minutos).
3. Atualizar a página do site: a zona exibida muda para a secundária.
4. Conferir o e-mail `ALARM: Primary-Website-Health-...` (pode demorar).

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Mensagens de erro de IAM no Route 53.** O laboratório pede para ignorar.
- **Caminho da verificação.** Deve ser `cafe`; senão o check pode falhar logo de início.
- **Esquecer de confirmar a assinatura do SNS.** O e-mail de alarme não chega.
- **Dois registros com o mesmo nome `www`.** É esperado no failover; o que muda é o ID e o tipo (primário ou secundário).
- **Esquecer o health check no registro primário** ou colocar um no secundário.
- **Cache de DNS.** A troca pode demorar alguns minutos; TTL de 15 segundos ajuda; atualizar a página.
- **Domínio da conta.** O nome tem dígitos exclusivos; copiar do console, não digitar.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Failover de DNS aumenta a disponibilidade: se o principal cai, o tráfego vai para o secundário sem intervenção.
- A verificação de integridade decide qual registro responde.
- TTL baixo acelera a troca, em troca de mais consultas ao DNS.
- Distribuir servidores em zonas diferentes protege contra falha de uma zona.
