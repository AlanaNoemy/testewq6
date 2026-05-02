# 🎬 Galeria de Filmes de Animação

Dashboard interativo com visualizações de dados sobre filmes de animação de 1878 a 2029, mostrando tendências, gêneros e análises financeiras.

## ✨ Funcionalidades

- 📊 **18.611** filmes analisados (+234.1% crescimento)
- 🎯 **Rating médio** de 6.5
- 📈 Análises por gênero, MPAA e tendências anuais
- 🎨 Visualizações interativas com ECharts
- 📱 Interface responsiva e moderna

## 🚀 Como executar localmente

```bash
# Instalar dependências
pip install -r requirements.txt

# Executar a aplicação
streamlit run app.py
```

## 🌐 Deploy no Streamlit Cloud

Este projeto está configurado para deploy automático no Streamlit Cloud.

### 📋 Pré-requisitos para deploy:
- ✅ Repositório público no GitHub
- ✅ Arquivo `requirements.txt` com todas as dependências
- ✅ Arquivo principal `app.py` na raiz
- ✅ Arquivo de dados `animation_movies_enriched_1878_2029.csv` incluído

### 🔗 Link do app:
[Visite o app no Streamlit Cloud](https://share.streamlit.io/[SEU_USUARIO]/[SEU_REPOSITORIO]/main/app.py)

*Substitua `[SEU_USUARIO]` e `[SEU_REPOSITORIO]` pelos seus dados do GitHub*
```

For local development against the `streamlit-echarts` source:

```sh
uv pip install -e ../streamlit-echarts --force-reinstall
```

To install a pre-release version from TestPyPI:

```sh
uv pip install --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ streamlit-echarts
```

## Run

```sh
streamlit run app.py
```

## Requirements

- Python >= 3.10
- `streamlit >= 1.53`
- `streamlit-echarts[pyecharts] >= 0.6.0` (v2, with ECharts 6)
- `pyecharts >= 2.0` (pulled in via the `[pyecharts]` extra)

## Contribute

- Add the example source code in the corresponding module in `demo_echarts` or `demo_pyecharts`.
- Add a line for your demo in `ST_xxx_DEMOS` at the end of the module.
- Check that your demo has been added with `streamlit run app.py`.
- Request a PR.
