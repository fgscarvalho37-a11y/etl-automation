# ETL Automation — Python

Pipeline de exemplo para **extrair, transformar e salvar dados** vindos de uma API pública, com registro de execução.

**Stack:** Python · Requests · Pandas · CSV · JSON  
**Fonte de demonstração:** [JSONPlaceholder](https://jsonplaceholder.typicode.com/)

## Fluxo de dados
1. **Extract:** requisita os posts da API.
2. **Transform:** normaliza os nomes das colunas, limpa textos, calcula palavras e filtra registros.
3. **Load:** exporta os dados preparados para `output/posts.csv`.
4. **Log:** registra o resultado em `output/etl_log.json`.

## Executar
```bash
git clone https://github.com/fgscarvalho37-a11y/etl-automation.git
cd etl-automation
pip install requests pandas
python etl.py
```

## Estrutura
- `etl.py` — extração, transformação, exportação e tratamento de erros.
- `output/posts.csv` — amostra de saída.
- `output/etl_log.json` — informações da última execução versionada.

**Status:** Projeto educacional de engenharia de dados. A execução requer acesso à API externa.

Desenvolvido por [Felipe Gomes](https://github.com/fgscarvalho37-a11y).