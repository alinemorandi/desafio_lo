# Pipeline de Dados: Desafio Técnico Transações
Este projeto implementa um pipeline de dados robusto seguindo a Medallion Architecture (Bronze, Silver e Gold), totalmente conteinerizado e com orquestração automatizada. A solução foca em Data Quality e monitoramento de métricas, conforme solicitado no desafio.

## 🏗️ Arquitetura e Estratégia de Dados
Para garantir a escalabilidade e a rastreabilidade dos dados, a pipeline foi dividida em três camadas lógicas:

1. Bronze (Ingestão Bruta): Persistência do arquivo CSV original no formato Parquet, incluindo metadados de auditoria como `_extraction_timestamp` para controle de linhagem.

2. Silver (Tratamento & Qualidade): Limpeza dos dados, tipagem de campos (`timestamp`, `amount`, `risk_score`) e execução do Data Quality Automatizado. Nesta etapa, calculamos o percentual de conformidade e removemos registros inconsistentes.

3. Gold (Consumo de Negócio): Criação de tabelas-resultado persistidas em um banco de dados SQLite para facilitar a auditoria e análise via SQL.

## 🛠️ Orquestração e Tecnologias
A orquestração foi desenhada para ser modular e idempotente:

* **Docker & Docker Compose:** Garante a execução fácil em qualquer ambiente através de containers.

* **Python & Pandas:** Processamento eficiente de dados.

* **SQLite:** Banco de dados relacional portátil para os resultados finais.

* **Gdown:** Automatização do download da fonte de dados original.

## 🚀 Como Executar o Projeto
Certifique-se de que o Docker e o Docker Compose estão instalados e rodando na sua máquina.

1. Clonar e Acessar o Repositório
```
cd desafio_lo
```

2. Subir o Ambiente e o Pipeline
O comando abaixo irá construir a imagem, baixar as dependências, executar toda a pipeline (Download -> Bronze -> Silver -> Gold) e subir a interface visual do banco de dados.
```
docker-compose up --build
```

3. Verificar os Resultados (Métricas de Qualidade)
Durante a execução, o terminal exibirá o Report de Qualidade automatizado:

* Total de registros processados.
* Quantidade de erros detectados (registros nulos ou malformados).
* Percentual de conformidade (SLA de Qualidade).

4. Consultar as Tabelas Finais (Interface Visual)
Para cumprir o requisito de avaliação da solução, incluímos um visualizador de banco de dados. Com o container rodando:

1. Abra seu navegador em: `http://localhost:8080`

2. Consulte as tabelas:
* `media_risco_regiao:` Ranking de risco por localidade.
* `top_3_vendas_recentes:` As 3 maiores vendas recentes por endereço.

## 📊 Regras de Negócio Implementadas
### Tabela 1: Risco por Região
Agrupamento por `location_region` com cálculo da média de `risk_score`, ordenado de forma decrescente para identificar áreas de maior criticidade.

### Tabela 2: Top 3 Vendas Recentes
Lógica de deduplicação para garantir que apenas o `timestamp` mais recente de cada `receiving_address` seja considerado em transações do tipo `sale`, selecionando os 3 maiores volumes financeiros (`amount`).