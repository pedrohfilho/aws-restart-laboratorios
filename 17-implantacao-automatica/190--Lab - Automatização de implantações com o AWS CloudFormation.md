# Automatização de implantações com o AWS CloudFormation (criar, atualizar e excluir uma pilha)

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. Ao fazer o laboratório, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Praticar a **infraestrutura como código**: implantar uma **pilha (stack)** do CloudFormation a partir de um modelo YAML (VPC, sub-rede e grupo de segurança), depois **editar o modelo** para acrescentar um bucket S3 e uma instância EC2, atualizar a pilha e, por fim, excluí-la (o CloudFormation apaga os recursos que criou). O laboratório é interativo: em vez de passos prontos para o S3 e o EC2, é preciso consultar a documentação. Não há recursos pré-criados. Duração prevista: cerca de 45 minutos.

## Conceitos

| Conceito | O que é |
|---|---|
| Modelo (template), em YAML ou JSON | Descreve a infraestrutura; a indentação (2 espaços) importa |
| `Parameters` | Entradas do modelo (aqui, faixas CIDR da VPC e da sub-rede, com valor padrão) |
| `Resources` | Recursos a criar |
| `Outputs` | Informações de saída (aqui, o grupo de segurança padrão da VPC) |
| Pilha (stack) | Conjunto de recursos criados por um modelo |
| `!Ref` | Referência a outro recurso ou parâmetro do mesmo modelo |
| Conjunto de alterações | Prévia do que será adicionado, alterado ou removido na atualização |

## Passo a passo previsto

**Tarefa 1: implantar a pilha**
1. Baixar o modelo `task1.yaml` (link do laboratório) e abrir em um **editor de texto** (não em editor de documentos).
2. Ler as três seções: `Parameters` (dois CIDRs), `Resources` (VPC, grupo de segurança e itens de rede) e `Outputs`.
3. **CloudFormation > Create stack > Upload a template file**, escolher o arquivo e avançar.
4. Nome da pilha `Lab`; manter os parâmetros padrão; avançar nas opções; na revisão, aceitar o aviso de nomes personalizados e **Create stack**.
5. Acompanhar as abas **Events** e **Resources** até `CREATE_COMPLETE` (o CloudFormation define a ordem, como criar a VPC antes da sub-rede). Opcional: ver a `Lab VPC` no console da VPC.

**Tarefa 2: acrescentar um bucket S3**
1. Editar o `task1.yaml`, em `Resources`, com o recurso do S3 (documentação "Amazon S3 Template Snippets"): só duas linhas, o identificador lógico e o `Type: AWS::S3::Bucket`, sem propriedades, indentado com dois espaços.
2. Na pilha `Lab`, **Update > Replace current template > Upload a template file** com o arquivo editado.
3. Avançar até a prévia: deve mostrar **Add** de um bucket e nada mais. **Update stack** e esperar `UPDATE_COMPLETE`.
4. Em **Resources**, o bucket aparece com um nome aleatório. O laboratório oferece o `task2.yaml` como gabarito.

**Tarefa 3: acrescentar uma instância EC2**
1. Em `Parameters`, adicionar o parâmetro `AmazonLinuxAMIID`, com tipo `AWS::SSM::Parameter::Value<AWS::EC2::Image::Id>` e valor padrão do caminho do Parameter Store da AMI Amazon Linux 2 mais recente (assim funciona em qualquer região).
2. Em `Resources`, adicionar a instância (`AWS::EC2::Instance`) com **só cinco propriedades**: `ImageId` (`!Ref AmazonLinuxAMIID`), `InstanceType` `t3.micro`, `SecurityGroupIds` (**lista** com `!Ref AppSecurityGroup`), `SubnetId` (`!Ref PublicSubnet`) e `Tags` com `Name = App Server`.
3. Atualizar a pilha com o novo modelo e conferir na aba **Resources** (gabarito: `task3.yaml`). Opcional: ver a instância `App Server` no EC2.

**Tarefa 4: excluir a pilha**
1. Selecionar `Lab`, **Delete** e confirmar. O status passa por `DELETE_IN_PROGRESS` e a pilha some.
2. Opcional: conferir que o bucket, a instância e a VPC foram removidos.

**Fim:** **End Lab** e confirmar.

## Dificuldades prováveis

- **Indentação do YAML.** Dois espaços por nível; tabulação quebra o arquivo.
- **Editor errado.** Usar editor de texto puro, não processador de texto.
- **`SecurityGroupIds` é lista.** Precisa do hífen: `- !Ref AppSecurityGroup`.
- **Nome do recurso na referência.** Tem de ser exatamente o identificador lógico definido no modelo (`AppSecurityGroup`, `PublicSubnet`).
- **Erro ao atualizar.** Ler a aba **Events** para achar a linha do erro; se travar, pedir ajuda ao instrutor ou comparar com o gabarito.
- **Esquecer de excluir a pilha** antes de encerrar: o `End Lab` limpa, mas é boa prática excluir.
- **Região.** Não mudar a região durante o laboratório.

## O que observei

_(preencher ao executar)_

## O que aprendi (previsto)

- Infraestrutura como código torna a implantação consistente, repetível e revisável.
- Atualizar uma pilha altera só o que mudou, sem recriar o resto.
- Parâmetros e referências (`!Ref`) reaproveitam valores e ligam recursos.
- Excluir a pilha remove tudo o que ela criou, o que ajuda a controlar custos.
