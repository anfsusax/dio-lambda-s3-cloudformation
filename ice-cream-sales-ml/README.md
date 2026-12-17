# Gelato Mágico: previsão de vendas de sorvete

Projeto de regressão que estima a quantidade diária de sorvetes vendidos a
partir da temperatura. O fluxo inclui preparação de dados, separação treino /
teste, avaliação, registro do modelo no MLflow e uma API HTTP para previsões.

> **Dados de demonstração:** `data/sales.csv` é sintético e serve apenas para
> demonstrar o pipeline. As métricas obtidas com ele não representam resultados
> de uma sorveteria real. Substitua-o por dados históricos autorizados antes de
> tomar decisões de produção.

## Requisitos

- Python 3.12 ou superior
- Docker (opcional, para executar a API em contêiner)

No PowerShell, a partir desta pasta:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip install -e .
```

## Treinar, avaliar e registrar

```powershell
python -m ice_cream_ml.train
```

O comando lê `data/sales.csv`, usa uma divisão treino/teste reproduzível,
treina uma regressão linear e imprime MAE, RMSE e R² no conjunto de teste. O
MLflow registra parâmetros, métricas e artefato do modelo; a versão mais
recente é associada ao alias `champion`. A execução também salva o modelo em
`artifacts/model.joblib`, um resumo em `artifacts/training_summary.json` e o
banco de tracking local em `mlflow.db`.

A interface web do MLflow pode ser aberta em `http://127.0.0.1:5000`. Para
visualizar os experimentos em outro terminal:

```powershell
mlflow ui --backend-store-uri sqlite:///mlflow.db --host 127.0.0.1 --port 5000
```

É possível apontar o treino para um servidor MLflow existente definindo
`MLFLOW_TRACKING_URI`. Para uso compartilhado/produção, configure um backend e
um armazenamento de artefatos persistentes; `mlflow.db` e os artefatos locais
são apenas para desenvolvimento.

## Testes

```powershell
python -m pytest
```

## API de inferência

Treine o modelo antes de iniciar a API:

```powershell
uvicorn ice_cream_ml.api:app --host 0.0.0.0 --port 8000
```

Verifique `http://127.0.0.1:8000/docs` ou faça uma previsão:

```powershell
Invoke-RestMethod -Method Post `
  -Uri http://127.0.0.1:8000/predict `
  -ContentType "application/json" `
  -Body '{"temperature_c": 30}'
```

Resposta:

```json
{"temperature_c":30.0,"predicted_sales":123.4}
```

A faixa aceita pela API é de 0 °C a 50 °C. A previsão é uma estimativa
contínua; não é arredondada silenciosamente. O modelo foi treinado em dados de
demonstração e não deve ser usado para decisões reais sem validação.

## Contêiner e implantação

Depois do treino, construa e execute a imagem:

```powershell
docker build -t gelato-magico-api .
docker run --rm -p 8000:8000 gelato-magico-api
```

O arquivo do modelo gerado pelo treino é incluído na imagem. Para publicar em
um serviço de contêiner na nuvem, envie a imagem para um registry privado e
configure o serviço para escutar na porta `8000`. AWS App Runner é uma opção;
revise a política de acesso, os custos, a região e os dados enviados antes de
publicar. O MLflow local e seus dados de demonstração não devem ser tratados
como infraestrutura de produção. Para carregar uma versão registrada em vez do
arquivo empacotado, configure `MLFLOW_MODEL_URI` como
`models:/GelatoMagicoSalesRegressor@champion` e defina `MLFLOW_TRACKING_URI`
para um servidor MLflow acessível pelo serviço. Use armazenamento persistente
para tracking e artefatos e forneça credenciais por um gerenciador de segredos,
nunca embutidas na imagem.

## Estrutura

```text
ice-cream-sales-ml/
├── data/sales.csv
├── src/ice_cream_ml/
│   ├── api.py
│   └── train.py
├── tests/
├── Dockerfile
├── pyproject.toml
└── requirements.txt
```

## Próximos passos

- Substituir os dados sintéticos por histórico real, limpo e autorizado.
- Incluir fatores relevantes como dia da semana, chuva, feriados e promoções.
- Comparar modelos e validar desempenho em períodos futuros, não apenas em
  uma divisão aleatória.
- Monitorar erro e desvio de dados após a implantação.
- Salvar evidências reais do treino, da interface MLflow e da resposta da API;
  nunca invente métricas nem publique dados sensíveis.
