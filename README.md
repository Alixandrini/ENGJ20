```markdown
# 🗺️ Programação Aplicada à Engenharia Cartográfica e de Agrimensura (ENGJ20)

[![Website](https://img.shields.io/badge/Website-Quarto-blue?style=flat&logo=quarto)](https://alixandrini.github.io/ENGJ20/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-brightgreen?style=flat&logo=python)](https://www.python.org/)
[![QGIS](https://img.shields.io/badge/PyQGIS-3.x-589632?style=flat&logo=qgis)](https://qgis.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> Repositório oficial do componente curricular **ENGJ20 — Programação Aplicada**, ofertado no 3º semestre da graduação em Engenharia de Agrimensura e Cartográfica da Universidade Federal da Bahia (UFBA).

Este repositório reúne cadernos didáticos, códigos-fonte, desafios de programação e scripts de automação projetados especificamente para a resolução de problemas práticos da topografia, geodésia, fotogrametria e geoprocessamento.

---

## 🎯 Proposta Pedagógica

Ao contrário das abordagens genéricas de introdução à programação, a disciplina adota um modelo 100% contextualizado no domínio geoespacial, dividido em três blocos complementares:


```

[Bloco 1: Fundamentos com Python] ➔ [Bloco 2: Jogos Cartográficos] ➔ [Bloco 3: Automação com PyQGIS]
(Google Colab / Jupyter)             (VS Code + CLI / Terminal)           (Console & Editor do QGIS)

```

1. **Fundamentos de Lógica e Estruturas de Dados:** Aprendizado de variáveis, condicionais, listas, laços, funções, matrizes e manipulação de arquivos através de problemas clássicos (conversão sexagesimal, azimute/distância, área por Gauss e cadernetas de nivelamento).
2. **Jogos Cartográficos e Scripts Estruturados:** Construção de interfaces de linha de comando (CLI) interativas, desafios geoespaciais em texto (batalha naval UTM, simuladores de nivelamento) e ajuste poligonal.
3. **Automação Espacial com PyQGIS:** Criação de camadas em memória, manipulação programática de feições, geoprocessamento em lote e geração automatizada de pranchas e layouts cartográficos em PDF.

---

## 🧭 Estrutura do Programa

| Bloco | Aula | Tema Central | Aplicação Cartográfica / Produto | Ambiente |
| :---: | :---: | :--- | :--- | :---: |
| **01** | **01** | Introdução e Teste Diagnóstico | Nivelamento e balizamento da turma | Colab |
| **01** | **02** | Variáveis, Operadores e I/O | Conversor de Coordenadas DMS $\leftrightarrow$ DD | Colab |
| **01** | **03** | Estruturas de Dados Básicas | Séries temporais GNSS e gestão de conjuntos | Colab |
| **01** | **04** | Laços (`for`/`while`) e Acumuladores | Caminhamento topográfico irradiado e azimutes | Colab |
| **01** | **05** | Funções e Modularização | Cálculo analítico de área por Gauss (Shoelace) | Colab |
| **01** | **06** | Matrizes e Álgebra com NumPy | Rotação e translação 2D de coordenadas de obras | Colab |
| **01** | **07** | Manipulação de Arquivos (`.csv`, `.txt`) | Parser de caderneta de nivelamento e laudo de erro | Colab |
| **01** | **08** | **Laboratório de Consolidação 01** | Pipeline: CSV $\rightarrow$ Gauss/Azimutes $\rightarrow$ Memorial TXT | Colab |
| **02** | **09** | Transição para VS Code e CLI | Quiz dinâmico de Projeções Cartográficas e Datum | VS Code |
| **02** | **10** | Exceções e Aleatoriedade | Simulador de Nivelamento ("O Desafio do Topógrafo") | VS Code |
| **02** | **11** | Matrizes Dinâmicas e Colisão 2D | Batalha Naval no Grid da Carta Topográfica UTM | VS Code |
| **02** | **12** | Modularização de Pacotes | Calculadora de Compensação Poligonal (Bowditch) | VS Code |
| **03** | **13** | Introdução ao PyQGIS | Plotador automático de estações em camadas `memory` | QGIS |
| **03** | **14** | Análise e Geometria Vetorial | Auditoria cadastral e buffer automatizado de APP | QGIS |
| **03** | **15** | Geoprocessamento em Lote | Reprojeção em lote de Shapefiles para GeoPackage | QGIS |
| **03** | **16** | Automação de Impressão | Gerador em lote de cadernos de plantas em PDF | QGIS |

---

## 🚀 Como Utilizar este Repositório

### 1. Acesso Online aos Cadernos (Google Colab)
Você pode executar e interagir diretamente com as aulas do Bloco 1 através dos links do Google Colab disponíveis na [página da disciplina](https://alixandrini.github.io/ENGJ20/).

### 2. Execução Local (VS Code & Terminal)
Para clonar e executar os scripts localmente em sua máquina:

```bash
# Clone o repositório
git clone [https://github.com/alixandrini/ENGJ20.git](https://github.com/alixandrini/ENGJ20.git)

# Acesse o diretório
cd ENGJ20

# Crie um ambiente virtual (recomendado)
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# ou: .venv\Scripts\activate  # Windows

# Instale as dependências básicas
pip install -r requirements.txt

```

### 3. Automação no QGIS (PyQGIS)

Para os códigos das Aulas 13 a 16:

1. Abra o **QGIS Desktop** (versão 3.28 LTR ou superior).
2. Pressione `Ctrl + Alt + P` para abrir o **Console Python**.
3. Abra o **Editor de Código** integrado, carregue o script `.py` correspondente e clique no botão **Executar**.

---

## 🛠️ Tecnologias e Bibliotecas

* **Linguagem Base:** Python 3.10+
* **Computação Científica e Visualização:** NumPy, Matplotlib
* **SIG e Automação Espacial:** QGIS (`qgis.core`, `qgis.gui`, `processing`)
* **Documentação e Publicação:** Quarto CLI, Markdown, Jupyter Notebooks

---

## 👨‍🏫 Docente Responsável

* **Prof. Dr. Mauro José Alixandrini Junior**
* Departamento de Engenharia de Transportes e Geodésia (DETG)
* Escola Politécnica — Universidade Federal da Bahia (UFBA)
* Página da disciplina: [alixandrini.github.io/ENGJ20](https://alixandrini.github.io/ENGJ20/)

---

## 📄 Licença

Este projeto está sob a licença [MIT](https://www.google.com/search?q=LICENSE) — sinta-se livre para utilizar, adaptar e distribuir o material para fins educacionais e profissionais, mantendo a atribuição original.

```
```