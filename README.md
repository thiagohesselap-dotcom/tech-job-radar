# 📡 TechJob Radar - Inteligência de Mercado & Match de Vagas

Automação em **Python** que consome dados reais de vagas de tecnologia via API REST, realiza mineração de texto nas descrições para mapear as tecnologias mais exigidas pelo mercado e calcula um índice de compatibilidade (*Match Score*) com o perfil técnico do candidato.

## 🚀 Diferenciais do Projeto
- **Zero Dependências Externas:** Desenvolvido apenas com bibliotecas nativas do Python (`urllib`, `json`, `csv`, `collections`), garantindo execução imediata em qualquer ambiente local ou nuvem (como **AWS EC2**).
- **Pronto para Business Intelligence (BI):** Gera automaticamente uma base estruturada em `.csv` pronta para alimentar dashboards no **Power BI** ou **Excel** (confira a amostra em `exemplo_relatorio_vagas.csv`).
- **Algoritmo de Match Score:** Cruza requisitos extraídos de textos não estruturados com o perfil técnico cadastrado, ranqueando as melhores oportunidades.

## 🛠️ Tecnologias & Conceitos Aplicados
- **Linguagem:** Python 3
- **Integração:** Consumo de API REST & Parsing de JSON
- **Análise de Dados:** Text Mining, operações com conjuntos (`Sets`) e frequência com `Counter`
- **Output:** Exportação automatizada de relatórios tabulares (`.csv`)

## 💻 Como Executar

```bash
# 1. Clone o repositório
git clone [https://github.com/thiagohesselap-dotcom/tech-job-radar.git](https://github.com/thiagohesselap-dotcom/tech-job-radar.git)

# 2. Acesse a pasta do projeto
cd tech-job-radar

# 3. Execute o script
python app.py
====================================================
RADAR DE MERCADO TECH - RESUMO EXECUTIVO
====================================================
Total de vagas analisadas: 30

Top Tecnologias mais exigidas:
  - PYTHON: 14 menções
  - AWS: 11 menções
  - SQL: 9 menções

Top 3 Vagas com maior compatibilidade:
  * Backend Python & Cloud Developer (CloudScale Tech) -> Match: 100%
Aqui tens o texto completo do README.md pronto para copiares e colares no editor:
# 📡 TechJob Radar - Inteligência de Mercado & Match de Vagas

Automação em **Python** que consome dados reais de vagas de tecnologia via API REST, realiza mineração de texto nas descrições para mapear as tecnologias mais exigidas pelo mercado e calcula um índice de compatibilidade (*Match Score*) com o perfil técnico do candidato.

## 🚀 Diferenciais do Projeto
- **Zero Dependências Externas:** Desenvolvido apenas com bibliotecas nativas do Python (`urllib`, `json`, `csv`, `collections`), garantindo execução imediata em qualquer ambiente local ou nuvem (como **AWS EC2**).
- **Pronto para Business Intelligence (BI):** Gera automaticamente uma base estruturada em `.csv` pronta para alimentar dashboards no **Power BI** ou **Excel** (confira a amostra em `exemplo_relatorio_vagas.csv`).
- **Algoritmo de Match Score:** Cruza requisitos extraídos de textos não estruturados com o perfil técnico cadastrado, ranqueando as melhores oportunidades.

## 🛠️ Tecnologias & Conceitos Aplicados
- **Linguagem:** Python 3
- **Integração:** Consumo de API REST & Parsing de JSON
- **Análise de Dados:** Text Mining, operações com conjuntos (`Sets`) e frequência com `Counter`
- **Output:** Exportação automatizada de relatórios tabulares (`.csv`)

## 💻 Como Executar

```bash
# 1. Clone o repositório
git clone [https://github.com/thiagohesselap-dotcom/tech-job-radar.git](https://github.com/thiagohesselap-dotcom/tech-job-radar.git)

# 2. Acesse a pasta do projeto
cd tech-job-radar

# 3. Execute o script
python app.py

📊 Exemplo de Saída no Terminal
====================================================
RADAR DE MERCADO TECH - RESUMO EXECUTIVO
====================================================
Total de vagas analisadas: 30

Top Tecnologias mais exigidas:
  - PYTHON: 14 menções
  - AWS: 11 menções
  - SQL: 9 menções

Top 3 Vagas com maior compatibilidade:
  * Backend Python & Cloud Developer (CloudScale Tech) -> Match: 100%

Desenvolvido por Thiago Hessel Apolinário | LinkedIn
