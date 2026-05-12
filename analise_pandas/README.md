# Análise de dados com Pandas — HydraSensor

Esta pasta concentra o trabalho de **análise com Pandas** sobre os eventos de acesso RFID, no mesmo formato da tabela `access_events` do backend (e do export `GET /v1/access-events/export.csv`).

## Conteúdo

| Arquivo / pasta | Descrição |
| --- | --- |
| `analysis_access_logs.ipynb` | Notebook com as métricas pedidas no trabalho (saídas das células). |
| `data/access_events_ficticio.csv` | Dados **fictícios** para demonstração enquanto não há volume real. |
| `generate_sample_access_csv.py` | Regenera o CSV fictício em `data/access_events_ficticio.csv`. |
| `README.md` | Este guia. |

## Dependências

Na **raiz** do repositório, com o `.venv` ativo:

```powershell
pip install -r requirements.txt
```

O projeto já inclui `pandas` e **`ipykernel`** (necessário para o Cursor/VS Code executar células do `.ipynb` por dentro do editor).

## No Cursor / VS Code: “Python environments” ou “Existing Jupyter server”?

Na **primeira vez** que você clica em rodar uma célula, o editor pergunta qual **kernel** usar. Isso é normal.

1. Escolha **Python Environments** (ambiente Python local).  
   Use **Existing Jupyter server** só se você já tiver subido manualmente um servidor Jupyter (por exemplo `jupyter lab`) e quiser conectar nele — para este projeto não é obrigatório.

2. Na lista de interpretadores, selecione o Python do **venv do HydraSensor**, por exemplo:
   - `.\.venv\Scripts\python.exe` (Windows), ou  
   - `./.venv/bin/python` (Linux / Mac).

3. Se não aparecer o `.venv`, crie e instale as dependências na raiz do repo:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

4. Depois use **Ctrl+Shift+P** → **Python: Select Interpreter** e marque o `.venv` do projeto. Abra de novo o notebook e rode a célula.

5. No canto **superior direito** do notebook costuma haver o seletor de kernel (nome do Python). Se estiver vazio ou errado, clique e repita o passo 2.

## Como rodar o notebook (duas formas)

### A) Dentro do Cursor / VS Code (recomendado)

Abra `analysis_access_logs.ipynb`, selecione o kernel como acima e use **Run All** ou o ▶ de cada célula.

### B) Navegador com Jupyter clássico

Se preferir o Jupyter no navegador:

```powershell
cd analise_pandas
pip install jupyter
jupyter notebook analysis_access_logs.ipynb
```

Depois use **Run All** no menu do Jupyter.

## Regenerar os dados fictícios

Na pasta `analise_pandas`:

```powershell
python generate_sample_access_csv.py
```

## Fontes de dados (além do fictício)

- **Export da API:** `GET /v1/access-events/export.csv` (com a API rodando).
- **Log local da aplicação:** `rfid_access_log.csv` na raiz do projeto (nome configurável por `APP_CSV_PATH`), ignorado pelo Git quando gerado em tempo real.

O notebook tenta, nesta ordem: CSV em `data/access_events_ficticio.csv` (pasta atual ou `analise_pandas/` se o diretório de trabalho for a raiz), depois `rfid_access_log.csv` na pasta atual ou na pasta pai.

## O que o notebook responde

- Quantas pessoas **entraram** na sala em um dia (eventos e pessoas distintas).
- Quantas pessoas **saíram** no dia.
- Quanto tempo um **colaborador específico** permaneceu na sala no dia (pares entrada → saída).
- Quantas tentativas de **acesso negado** no dia.
- Quantas tentativas de **invasão** (tag desconhecida) no dia.
- **Ranking** de colaboradores cadastrados **sem permissão** que mais tentaram acessar (`acesso_negado`).

Para trocar o dia analisado ou o colaborador da seção 5.1, edite as variáveis indicadas nas células do notebook.

## Relação com o restante do projeto

O backend Flask grava em SQLite (`access_events`) e pode espelhar em CSV. Esta análise é independente da API: basta um arquivo CSV no formato esperado. O modelo de campos segue o documento de modelo de banco do HydraSensor.
