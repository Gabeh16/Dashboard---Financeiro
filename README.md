# Dashboard Financeiro simples com Python

Projeto desenvolvido em Python para análise e visualização de gastos financeiros a partir de arquivos CSV.

O sistema realiza leitura de dados, processamento das informações e geração de gráficos para facilitar o acompanhamento financeiro.

---

## Funcionalidades

* Leitura de arquivos CSV
* Organização de dados financeiros
* Cálculo de gastos totais
* Agrupamento de despesas por categoria
* Visualização gráfica dos gastos
* Geração automática de gráficos
* Estrutura preparada para futuras expansões

---

## Tecnologias utilizadas

* Python
* Pandas
* Matplotlib

---

## Estrutura do projeto

```txt
finance-dashboard/
│
├── main.py
├── gastos.csv
├── requirements.txt
├── README.md
└── grafico.png
```

---

## Exemplo de dados utilizados

```csv
data,categoria,valor
01/05/2026,Mercado,120
02/05/2026,Transporte,40
03/05/2026,Lazer,80
```

---

## Como executar

### 1. Clonar o repositório

```bash
git clone https://github.com/SEU_USUARIO/finance-dashboard.git
```

### 2. Acessar a pasta do projeto

```bash
cd finance-dashboard
```

### 3. Criar ambiente virtual

```bash
python -m venv .venv
```

### 4. Ativar ambiente virtual

Windows:

```bash
.venv\Scripts\activate
```

### 5. Instalar dependências

```bash
pip install -r requirements.txt
```

### 6. Executar o projeto

```bash
python main.py
```

---

## Objetivo do projeto

Este projeto foi desenvolvido com foco em prática de:

* Manipulação de dados com Pandas
* Automação de análises
* Geração de gráficos com Matplotlib
* Estruturação de projetos Python
* Visualização de dados

---

## Possíveis melhorias futuras

* Dashboard interativo
* Interface gráfica
* Exportação PDF
* Filtros por período
* Comparação mensal
* Controle de metas financeiras

---

## Autor

Desenvolvido por Gabriel.
