# Desafio: criar uma VPC e uma instância EC2 com um modelo do CloudFormation

> **Status: rascunho antecipado.** Escrito a partir das instruções do laboratório, antes de executá-lo. O modelo abaixo é uma proposta minha e precisa ser testado e corrigido ao fazer o laboratório. Ao fazer, validar os passos e preencher "O que observei".

## Objetivo e ambiente

Laboratório de desafio, sem passo a passo. Escrever um **modelo do CloudFormation** que crie, em uma só pilha: uma VPC, um internet gateway anexado a ela, um grupo de segurança com **SSH de qualquer lugar**, uma **sub-rede privada** e uma instância **EC2 `t3.micro`** dentro dessa sub-rede. Não é preciso acessar a instância por SSH. É necessário refazer o modelo até tudo ser criado sem erro e **avisar o instrutor** quando a pilha funcionar, para a revisão. O laboratório não tem recursos prontos; o acesso a serviços é limitado ao necessário. Duração: não informada no enunciado.

## Particularidades do ambiente

- Há um **terminal no navegador**, ao lado das instruções (liga e desliga pela caixa **Terminal** no topo), já com as credenciais da AWS CLI configuradas. Dá para testar com `aws sts get-caller-identity`.
- O terminal também tem Python 3 com `boto3`.
- O console abre pelo botão **AWS**, depois de iniciar o laboratório (o texto pede para esperar o status "in creation").

## Requisitos do modelo

| Recurso | Observação |
|---|---|
| `AWS::EC2::VPC` | CIDR, por exemplo `10.0.0.0/16` |
| `AWS::EC2::InternetGateway` e `AWS::EC2::VPCGatewayAttachment` | Gateway anexado à VPC |
| `AWS::EC2::SecurityGroup` | Regra de entrada SSH (porta 22) de `0.0.0.0/0`, como o enunciado pede |
| `AWS::EC2::Subnet` (privada) | Dentro da VPC, por exemplo `10.0.1.0/24` |
| `AWS::EC2::Instance` | `t3.micro` na sub-rede privada, com o grupo de segurança |

## Proposta de modelo (a validar)

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Description: Desafio - VPC, gateway, grupo de seguranca, sub-rede privada e EC2

Parameters:
  AmazonLinuxAMIID:
    Type: AWS::SSM::Parameter::Value<AWS::EC2::Image::Id>
    Default: /aws/service/ami-amazon-linux-latest/amzn2-ami-hvm-x86_64-gp2

Resources:
  VPC:
    Type: AWS::EC2::VPC
    Properties:
      CidrBlock: 10.0.0.0/16
      EnableDnsHostnames: true
      Tags:
        - Key: Name
          Value: Desafio VPC

  InternetGateway:
    Type: AWS::EC2::InternetGateway

  GatewayAttachment:
    Type: AWS::EC2::VPCGatewayAttachment
    Properties:
      VpcId: !Ref VPC
      InternetGatewayId: !Ref InternetGateway

  PrivateSubnet:
    Type: AWS::EC2::Subnet
    Properties:
      VpcId: !Ref VPC
      CidrBlock: 10.0.1.0/24
      Tags:
        - Key: Name
          Value: Private Subnet

  SshSecurityGroup:
    Type: AWS::EC2::SecurityGroup
    Properties:
      GroupDescription: Allow SSH
      VpcId: !Ref VPC
      SecurityGroupIngress:
        - IpProtocol: tcp
          FromPort: 22
          ToPort: 22
          CidrIp: 0.0.0.0/0

  AppInstance:
    Type: AWS::EC2::Instance
    Properties:
      ImageId: !Ref AmazonLinuxAMIID
      InstanceType: t3.micro
      SubnetId: !Ref PrivateSubnet
      SecurityGroupIds:
        - !Ref SshSecurityGroup
      Tags:
        - Key: Name
          Value: Private Instance
```

## Passo a passo previsto

1. **Start Lab**, esperar o terminal e o console ficarem prontos; opcionalmente testar a CLI com `aws sts get-caller-identity`.
2. Escrever o modelo em um arquivo (por exemplo, `desafio.yaml`) no terminal do navegador ou localmente.
3. Validar a sintaxe: `aws cloudformation validate-template --template-body file://desafio.yaml`.
4. Criar a pilha: `aws cloudformation create-stack --stack-name desafio --template-body file://desafio.yaml` (ou pelo console, **CloudFormation > Create stack > Upload a template file**). Se o enunciado do ambiente limitar as permissões, ajustar o que for preciso (por exemplo, `--capabilities` só é necessário se houver recursos de IAM).
5. Acompanhar `describe-stack-events` (e `describe-stacks`) e corrigir os erros até `CREATE_COMPLETE`.
6. **Avisar o instrutor** e mostrar a pilha funcionando.
7. Opcional: excluir a pilha ao terminar, para não deixar recursos.
8. **End Lab**.

## Dificuldades prováveis

- **Indentação do YAML.** Dois espaços por nível; tabulação quebra o arquivo.
- **Ordem e dependências.** O gateway precisa estar anexado à VPC; o CloudFormation resolve a ordem pelas referências (`!Ref`).
- **`SecurityGroupIds` é lista.** Cada item com hífen.
- **A AMI.** Usar o parâmetro do Parameter Store evita ID fixo e funciona em qualquer região; se o ambiente bloquear a leitura do parâmetro, usar um ID de AMI válido da região.
- **Sub-rede sem rota para a internet.** Como a sub-rede é privada, não precisa de rota para o gateway; o gateway só precisa estar anexado, como o enunciado exige.
- **Permissões limitadas** no laboratório: ler as mensagens de erro nos eventos da pilha.
- **Nome do tipo do recurso errado** (`AWS::EC2::...`): conferir na documentação do CloudFormation.

## O que observei

_(preencher ao executar; anotar os erros que apareceram e o modelo final que funcionou)_

## O que aprendi (previsto)

- Escrever um modelo do zero consultando a documentação dos tipos de recurso.
- Iterar usando `validate-template`, eventos da pilha e correções até funcionar.
- Entender como VPC, gateway, grupo de segurança, sub-rede e instância se ligam por referências.
