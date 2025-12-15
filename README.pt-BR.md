# 🎮 Pokédex — Generation Prediction (Terminal UI)

[![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)](https://www.python.org/)
[![Scikit-Learn](https://img.shields.io/badge/scikit--learn-ML-orange?logo=scikitlearn)](https://scikit-learn.org/)
[![Textual](https://img.shields.io/badge/Textual-TUI-blueviolet)](https://textual.textualize.io/)
[![Kaggle Dataset](https://img.shields.io/badge/dataset-Kaggle-20BEFF?logo=kaggle)](https://www.kaggle.com/datasets/rounakbanik/pokemon)
[![Status](https://img.shields.io/badge/Status-Hobby%20Project-pink)](#)

---

Este projeto é um **aplicativo baseado em terminal** desenvolvido em Python que utiliza **aprendizado de máquina** para **prever a geração de um Pokémon** com base em seus atributos.

Ele é executado **inteiramente no terminal**, apresentando uma **interface limpa, minimalista e em tons pastéis** implementada com **Textual**, combinando **aprendizado de máquina, design de interface do usuário e estética** sem depender de tecnologias da web.

---

## 🧠 O que foi feito (explicação simples)

1. Foi utilizado um dataset público de Pokémon com atributos reais
   (fonte: [Kaggle Dataset](https://www.kaggle.com/datasets/rounakbanik/pokemon)).
2. Os dados passaram por **limpeza e tratamento** (valores ausentes, tipos mistos, normalização).
3. As variáveis categóricas foram convertidas usando **One-Hot Encoding**.
4. Foram treinados **três modelos de Machine Learning** para prever a geração do Pokémon.
5. Os modelos foram avaliados usando **hold-out (70/30)**.
6. Os resultados foram integrados a uma **interface interativa em terminal**, construída com Textual.

---

## 🔍 O problema abordado

Dado um Pokémon com informações como:
- tipo primário e secundário
- estatísticas base
- taxa de captura
- peso, altura e atributos derivados

o sistema tenta responder:

> **“De qual geração esse Pokémon provavelmente é?”**

---

## 🧠 Modelos utilizados

| Modelo | Descrição |
|------|----------|
| 🌳 Decision Tree | Árvore de decisão com profundidade controlada |
| 🌲 Random Forest | Conjunto de árvores com votação |
| 🧠 MLP | Rede neural densa (Multi-Layer Perceptron) |

Cada modelo gera uma previsão independente, permitindo **comparação direta de desempenho**.

---

## 📊 Dataset

- **Fonte:** Kaggle  
- **Nome:** Pokémon with stats  
- **Link:** https://www.kaggle.com/datasets/rounakbanik/pokemon  

O arquivo `pokemon.csv` deve estar na **mesma pasta** do script principal.

---

## 🖥️ Interface (Terminal UI)

A interface foi construída usando **Textual**, uma biblioteca moderna para aplicações ricas em terminal.

### Funcionalidades
- Interface pastel (amarelo suave, bordas azuis, fundo rosa claro)
- Sidebar com ações principais
- Busca por nome de Pokémon
- Previsão com Pokémon aleatório
- Cartão informativo do Pokémon
- Tabela comparativa com previsões dos modelos
- Visualização das acurácias

### Atalhos
- `r` → Pokémon aleatório  
- `s` → Buscar por nome  
- `enter` → Executar busca  
- `q` → Sair  

---

## 🎨 Estilo visual

- Fundo rosa extremamente claro
- Superfícies em amarelo suave
- Bordas azuis discretas
- Layout limpo e organizado
- Sem emojis ou elementos distrativos

> 💡 **Dica:** para melhor aparência, utilize uma fonte monoespaçada moderna no terminal:
> - JetBrains Mono  
> - Cascadia Mono  
> - Fira Code  

---

## 📈 Avaliação dos modelos

As acurácias variam conforme o split, mas seguem o padrão:

- **Decision Tree:** desempenho estável
- **Random Forest:** melhor desempenho geral
- **MLP:** competitivo, mas sensível à escala dos dados

O objetivo do projeto **não é maximizar performance**, mas explorar integração entre **Machine Learning e interfaces em terminal**.

---

## ⚙️ Como usar

```bash
pip install numpy pandas scikit-learn textual
python pokedex_clean.py
````

---

## 🗂️ Estrutura do projeto

```
.
├── pokedex_clean.py
├── pokemon.csv
└── README.md
```

---

## 🧪 Observações técnicas

* One-Hot Encoding para variáveis categóricas
* StandardScaler para a rede neural
* Train/test split estratificado
* Modelos treinados com `random_state=42`
* Interface desacoplada da lógica de ML

---

## 🚀 Motivação

Este projeto foi desenvolvido **por hobby**, com o objetivo de:

* Explorar **interfaces modernas em terminal**
* Praticar **Machine Learning aplicado**
* Trabalhar estética fora do ambiente web
* Criar algo funcional, mas também visualmente agradável

---

## 🛠️ Possíveis melhorias futuras

* Histórico de previsões
* Temas alternativos de cores
* Tela inicial animada
* Comparação estatística mais detalhada entre modelos
* Exportação de resultados

---

## 👩‍💻 Autoria

* **Autora:** Laura Barbosa Henrique
* **Contato:** `laura.henrique@mail.uft.edu.br`

---

## ⚖️ Licença

Projeto de uso educacional e experimental.
Código livre para estudo, modificação e aprendizado.

---

## 🧾 Resumo simples

> “Treinei modelos de Machine Learning para prever a geração de um Pokémon e apresentei os resultados em uma interface limpa e interativa em terminal.
> O foco não é apenas a acurácia, mas a experiência e o design da aplicação.”
