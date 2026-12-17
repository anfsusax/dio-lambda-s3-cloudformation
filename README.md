# Laboratório: tarefas automatizadas com AWS Lambda e Amazon S3

Este repositório documenta o desafio da DIO sobre automação com AWS Lambda,
Amazon S3 e AWS CloudFormation. O material de referência do desafio usa
**S3 Object Lambda**: uma função Lambda processa uma solicitação de acesso ao
objeto e devolve uma resposta ao solicitante, sem alterar o objeto original no
bucket.

> **Disponibilidade importante:** desde 7 de novembro de 2025, o S3 Object
> Lambda está disponível somente para clientes existentes que já utilizavam o
> serviço e para parceiros APN selecionados. Se sua conta não tiver acesso, não
> tente contornar essa restrição. Registre a limitação e use a alternativa
> indicada pela AWS para novos projetos.

Este repositório é documentação de estudo, não uma implantação executada. Os
campos de registro devem ser preenchidos com o que você observou nas aulas e
na sua própria conta; não declare uma execução que não realizou.

## Objetivos de aprendizagem

- Entender a integração entre Amazon S3, S3 Object Lambda e AWS Lambda.
- Reconhecer como o CloudFormation automatiza a criação e a configuração dos
  recursos.
- Documentar pré-requisitos, validações, resultados e aprendizados.
- Compartilhar o registro técnico em um repositório público no GitHub.

## Como funciona

No fluxo do S3 Object Lambda, o aplicativo acessa um ponto de acesso Object
Lambda. O serviço invoca uma função Lambda configurada para a operação,
normalmente `GetObject`. A função pode ler o objeto por meio do ponto de acesso
de suporte, aplicar uma transformação e devolver a resposta. O objeto original
armazenado no S3 permanece inalterado.

Este fluxo não é o mesmo que uma notificação S3 que invoca Lambda após um
upload: aqui, a invocação acontece durante uma solicitação de acesso ao objeto.

O exemplo padrão mantido pela AWS retorna o conteúdo sem transformação. Ele
serve como ponto de partida para que a lógica de processamento seja
personalizada. O template CloudFormation do exemplo também configura recursos
relacionados, permissões IAM e a função Lambda.

```text
Aplicativo
   |
   v
Ponto de acesso S3 Object Lambda
   |                         |
   | invoca                  | lê o objeto
   v                         v
Função AWS Lambda <--- Ponto de acesso de suporte ---> Bucket S3
   |
   v
Resposta (opcionalmente transformada) ao aplicativo
```

## Estrutura do repositório

```text
.
├── README.md
├── docs/
│   └── anotacoes.md
├── trilha-net-banco-de-dados-desafio/
│   ├── README.md
│   └── consultas.sql
├── cpf-validator-azure-functions/
│   └── README.md
└── ice-cream-sales-ml/
    └── README.md
```

O template e os exemplos de função são mantidos no
[repositório de exemplo da AWS](https://github.com/aws-samples/amazon-s3-object-lambda-default-configuration);
este projeto os referencia em vez de manter uma cópia possivelmente
desatualizada.

## Pré-requisitos para a prática

- Acesso elegível ao S3 Object Lambda, conforme a disponibilidade atual da AWS.
- Uma conta AWS e uma região onde os recursos necessários possam ser criados.
- AWS CLI configurada ou acesso ao Console AWS.
- Um bucket S3 com objetos de teste.
- Um ponto de acesso S3 de suporte associado ao bucket; alternativamente, o
  template pode criar um, se configurado para isso.
- Um bucket S3 com versionamento habilitado para armazenar o pacote de
  implantação da função Lambda.
- Configuração do bucket para delegar o controle de acesso aos pontos de acesso,
  conforme os requisitos do template oficial.
- Permissões para criar recursos do CloudFormation, S3, Lambda e IAM.

Revise os custos atuais antes de implantar. O uso de S3, Lambda, CloudWatch e
outros recursos pode gerar cobranças. Não habilite métricas ou alarmes
opcionais sem avaliar seus custos.

## Roteiro de implantação

Siga as aulas e confirme os parâmetros no README do
[exemplo oficial da AWS](https://github.com/aws-samples/amazon-s3-object-lambda-default-configuration)
antes de executar. Os nomes de runtime e a estrutura do pacote podem mudar ao
longo do tempo.

1. Confirme se sua conta pode usar S3 Object Lambda.
2. Crie ou selecione o bucket S3 que contém os objetos a processar. O bucket e
   o ponto de acesso precisam estar na mesma região e conta conforme os
   requisitos do template.
3. Crie ou selecione um ponto de acesso S3 de suporte associado ao bucket.
4. Baixe/construa o pacote de implantação da função indicado pelo exemplo
   oficial e envie-o para um bucket S3 com versionamento habilitado.
5. Anote o nome do bucket do pacote, a chave do objeto e o identificador da
   versão retornado pelo S3.
6. Valide o template baixado e revise os parâmetros e permissões antes de
   implantar.
7. Implante a stack CloudFormation com os nomes de recursos disponíveis e a
   capacidade IAM exigida pelo template.
8. Teste a operação habilitada usando o ARN do ponto de acesso Object Lambda e
   um objeto não sensível.
9. Consulte os eventos da stack e os logs da função para investigar falhas.
10. Após salvar resultados necessários, remova os recursos conforme a seção de
    limpeza abaixo.

Exemplo de validação do template no PowerShell (ajuste o caminho e a região):

```powershell
aws cloudformation validate-template --template-body file://s3objectlambda_defaultconfig.yaml --region us-east-1
```

O comando de implantação depende dos valores da sua conta e dos parâmetros
obrigatórios documentados pela AWS. **Não copie placeholders como se fossem
valores válidos e não publique IDs de conta, ARNs privados, credenciais ou
outros dados sensíveis.** O template cria recursos IAM, portanto a implantação
exige a confirmação explícita da capacidade `CAPABILITY_IAM`. Exemplo de
formato para PowerShell, substituindo cada valor entre `<...>`:

```powershell
aws cloudformation deploy --template-file .\s3objectlambda_defaultconfig.yaml --stack-name "<nome-da-stack>" --region us-east-1 --parameter-overrides "ObjectLambdaAccessPointName=<nome-olap>" "SupportingAccessPointName=<nome-ponto-apoio>" "S3BucketName=<bucket-de-dados>" "LambdaFunctionS3BucketName=<bucket-do-pacote>" "LambdaFunctionS3Key=<chave-do-zip>" "LambdaFunctionRuntime=<runtime-validado>" "LambdaFunctionS3ObjectVersion=<id-da-versao>" --capabilities CAPABILITY_IAM
```

O nome e os valores dos parâmetros devem corresponder à versão atual do
template. Se for solicitado que o template crie o ponto de acesso de suporte,
consulte a documentação oficial sobre `CreateNewSupportingAccessPoint` e não
informe um ponto de acesso inexistente.

Após a implantação, consulte o estado da stack:

```powershell
aws cloudformation describe-stacks --stack-name "<nome-da-stack>" --region us-east-1 --query "Stacks[0].{Status:StackStatus,Outputs:Outputs}"
```

Para validar o comportamento após uma implantação autorizada, use a operação
suportada e habilitada no ponto de acesso. Exemplo para `GetObject`:

```powershell
aws s3api get-object --bucket "<ARN-do-ponto-de-acesso-Object-Lambda>" --key "<chave-do-objeto>" .\resultado-teste
```

No modelo padrão, espera-se receber o objeto sem transformação. Uma alteração
personalizada na função pode mudar a resposta, mas não o objeto de origem.

## Limpeza

Antes de excluir a stack, verifique quais recursos ela administra e quais foram
criados manualmente. Faça backup dos dados necessários. Excluir um bucket não
é reversível quando os objetos são removidos; buckets versionados também podem
exigir a exclusão de versões e marcadores. Consulte o estado e as saídas da
stack, remova os recursos manuais que não são gerenciados por ela e só então
exclua a stack seguindo a documentação AWS. Para uma stack que você confirmou
ser segura para remover:

```powershell
aws cloudformation delete-stack --stack-name "<nome-da-stack>" --region us-east-1
aws cloudformation wait stack-delete-complete --stack-name "<nome-da-stack>" --region us-east-1
```

O bucket de dados e o bucket versionado que recebeu o pacote podem ter sido
criados fora da stack. Verifique-os separadamente e não os remova se ainda
precisar dos dados ou do artefato.

## Registro da prática

Use [`docs/anotacoes.md`](docs/anotacoes.md) para documentar o que você
realmente assistiu, tentou e observou. O registro inclui campos em aberto para
não presumir acesso ao serviço nem inventar resultados. Não inclua credenciais,
tokens, senhas, IDs de conta ou informações privadas.

## Entrega na DIO

Depois de assistir às aulas e completar as anotações com sua experiência real:

1. Crie um repositório público no GitHub e envie estes arquivos.
2. Revise se o README explica o objetivo, o fluxo, os pré-requisitos e os
   aprendizados.
3. Se adicionar capturas de tela, remova informações sensíveis e organize-as em
   uma pasta `images/`.
4. Envie o link do repositório na plataforma DIO com uma breve descrição.

## Outros projetos DIO

O subdiretório
[`trilha-net-banco-de-dados-desafio/`](trilha-net-banco-de-dados-desafio/README.md)
contém as 12 consultas SQL do desafio de banco de dados da trilha .NET.

O subdiretório [`ice-cream-sales-ml/`](ice-cream-sales-ml/README.md) contém um
projeto independente de regressão para previsão de vendas de sorvete, com
treinamento em Python, registro MLflow e API de inferência.

O subdiretório
[`cpf-validator-azure-functions/`](cpf-validator-azure-functions/README.md)
contém um microsserviço HTTP para validação estrutural de CPF com Azure
Functions.

## Referências

- [Desafio DIO: Executando tarefas automatizadas com Lambda Function e S3](http://hermes.dio.me/files/assets/36d9c1fc-b2b4-4af7-9bc5-2240f06fddfb.zip)
- [AWS: Automatizar a configuração do S3 Object Lambda com CloudFormation](https://docs.aws.amazon.com/pt_br/AmazonS3/latest/userguide/olap-using-cfn-template.html)
- [AWS: Criar pontos de acesso do Object Lambda](https://docs.aws.amazon.com/pt_br/AmazonS3/latest/userguide/olap-create.html)
- [AWS: Alteração de disponibilidade do S3 Object Lambda](https://docs.aws.amazon.com/AmazonS3/latest/userguide/amazons3-ol-change.html)
- [Exemplo oficial AWS: S3 Object Lambda Default Configuration](https://github.com/aws-samples/amazon-s3-object-lambda-default-configuration)
- [AWS CloudFormation — Guia do usuário](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html)
- [AWS Lambda — Guia do desenvolvedor](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html)
- [GitHub Quick Start da DIO](https://github.com/digitalinnovationone/github-quickstart)
- [Sintaxe básica de Markdown no GitHub](https://docs.github.com/pt/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
