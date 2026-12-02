# Introdução ao Amazon DynamoDB: tabela, itens, consulta e exclusão

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Criar no DynamoDB (banco NoSQL gerenciado, chave-valor e documentos) uma tabela `Music` com uma biblioteca musical, inserir e corrigir itens, consultar por `Query` e por `Scan` e, no fim, apagar a tabela. Tudo no console, sem recursos pré-criados. Duração prevista: cerca de 35 minutos.

## Conceitos

| Conceito | O que é |
|---|---|
| Tabela | Coleção de itens sobre um assunto |
| Item | Equivale a uma linha; identificado de forma única |
| Atributo | Equivale a uma coluna; cada item pode ter atributos diferentes |
| Chave de partição (`Artist`) | Define onde o item é guardado |
| Chave de classificação (`Song`) | Junto com a de partição, identifica o item de forma única |
| Query | Busca pela chave; rápida porque é indexada |
| Scan | Percorre a tabela inteira; mais lento e caro em tabelas grandes |

## Passo a passo previsto

**Tarefa 1: criar a tabela**
1. **DynamoDB > Create table**, nome `Music`.
2. Chave de partição `Artist` (String) e de classificação `Song` (String); manter o restante padrão.
3. **Create table** e esperar o status **Active** (menos de 1 minuto).

**Tarefa 2: adicionar itens** (tabela `Music` > **Actions > Create item**)

| Artist | Song | Album | Year | Extra |
|---|---|---|---|---|
| Pink Floyd | Money | The Dark Side of the Moon | 1973 (Number) | — |
| John Lennon | Imagine | Imagine | 1971 (Number) | Genre = Soft rock |
| Psy | Gangnam Style | Psy 6 (Six Rules), Part 1 | 2011 (Number) | LengthSeconds = 219 (Number) |

Só a chave de partição e a de classificação são obrigatórias; os outros atributos variam de item para item.

**Tarefa 3: corrigir um item**
1. **Explore items > Music**, abrir o item de `Psy`.
2. Mudar `Year` de 2011 para 2012 e **Save changes**.

**Tarefa 4: consultar**
1. **Scan/Query items > Query** com `Artist = Psy` e `Song = Gangnam Style`; **Run**. O item aparece rápido.
2. Trocar para **Scan**, abrir **Filters**: atributo `Year`, tipo **Number**, valor `1971`; **Run**. Só a música de 1971 aparece.

**Tarefa 5: apagar a tabela**
1. Tabelas > `Music` > **Actions > Delete table**.
2. Digitar `delete` e confirmar.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Tipo do atributo errado.** `Year` precisa ser **Number**; como String, o filtro por 1971 não acha nada.
- **Esquecer a chave de classificação** ao criar a tabela. Sem ela, a Query com `Song` não existe.
- **Query x Scan.** Para a Query, os dois campos de chave precisam estar preenchidos.
- **Tabela ainda criando.** Esperar o status **Active** antes de criar itens.
- **Nomes de atributos com maiúsculas.** O DynamoDB diferencia `Year` de `year`.
- **Consoles com menus um pouco diferentes.** O texto do lab cita caminhos que podem ter mudado de nome.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- NoSQL não exige esquema fixo: cada item pode ter atributos diferentes.
- A chave de partição, e opcionalmente a de classificação, identifica os itens.
- Query usa a chave (rápido); Scan lê tudo (lento em tabelas grandes).
- DynamoDB é totalmente gerenciado e responde em milissegundos em qualquer escala.
- Diferença prática entre relacional (Aurora, laboratório anterior) e NoSQL.
