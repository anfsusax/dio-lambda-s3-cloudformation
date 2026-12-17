# Microsserviço de validação de CPF — Azure Functions

Função HTTP sem estado que valida a estrutura e os dígitos verificadores de um
CPF. O serviço não consulta a Receita Federal, não confirma se o número foi
emitido ou está regular e não verifica a identidade do solicitante.

## Privacidade e segurança

- O CPF é processado em memória e não é retornado, persistido ou escrito em
  logs pela aplicação.
- O endpoint limita o corpo da requisição a 1 KiB e aceita somente CPF com 11
  dígitos, com ou sem a pontuação padrão.
- A função exige chave (`AuthLevel.FUNCTION`). Em produção, use HTTPS e
  armazene a chave em um gerenciador de segredos. Para uma API pública,
  considere Azure API Management, autenticação e limites de taxa.
- Um resultado `valid: true` confirma apenas o formato e os dígitos
  verificadores, não a existência ou titularidade do CPF.

## Contrato HTTP

`POST /api/cpf/validate`

```json
{"cpf":"012.345.678-90"}
```

Uma requisição com o campo `cpf` como texto retorna HTTP 200 e apenas o
resultado da validação:

```json
{"valid":true}
```

Texto CPF malformado ou com dígitos verificadores inválidos retorna
`{"valid":false}`. JSON inválido, campo ausente ou `cpf` que não seja texto
retorna HTTP 400. Corpos acima de 1 KiB retornam HTTP 413.

## Executar localmente

Requisitos: Python 3.12, Azure Functions Core Tools v4 e Azurite para o
armazenamento de desenvolvimento.

No PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
Copy-Item local.settings.json.example local.settings.json
func start
```

Com o host em execução, envie uma requisição local:

```powershell
Invoke-RestMethod -Method Post `
  -Uri http://localhost:7071/api/cpf/validate `
  -ContentType "application/json" `
  -Body '{"cpf":"01234567890"}'
```

## Testes

```powershell
python -m pytest
```

## Publicar no Azure

Crie uma Function App Linux com runtime Python 3.12, Functions runtime v4,
plano de consumo e uma conta de armazenamento. Configure a autenticação e
secrets pelo Azure; não envie `local.settings.json` nem chaves ao repositório.
Depois, a partir desta pasta, publique com Azure Functions Core Tools:

```powershell
func azure functionapp publish <nome-da-function-app>
```

O endpoint publicado é
`https://<nome-da-function-app>.azurewebsites.net/api/cpf/validate`. Envie a
chave da função no cabeçalho `x-functions-key`, não no URL, para reduzir a
exposição em histórico e logs. A publicação na nuvem não é executada por este
projeto; monitore custos, métricas e políticas de retenção antes de habilitar
telemetria.
