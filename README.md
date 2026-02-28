# Hunsrik Matrix Lab 🧬

Este é um laboratório de análise linguística profunda para o dialeto **Hunsrik Riograndense**. O projeto utiliza modelos de linguagem de última geração (Gemini 3 Flash) para transformar textos brutos em **Cartuchos de Conhecimento** estruturados, facilitando o estudo etimológico e gramatical.

## 🚀 Funcionalidades Principais

* **Extração de Cartucho (Matrix Mode):** Processa o texto uma única vez para gerar um inventário completo de termos, etimologia e gramática.
* **Leitura Sincronizada:** Interface em duas colunas com destaque visual (*hover*) que conecta a frase original em Hunsrik à sua tradução em tempo real.
* **Inventário Inteligente:** Separa termos comuns de vocabulário raro ou idiomatismos, focando o esforço de aprendizado no que realmente importa.
* **Etimologia Profunda:** Rastreia as raízes germânicas (Hochdeutsch) e as adaptações fonéticas e lexicais ocorridas no Brasil (adstrato do Português).
* **Portabilidade:** Exporta toda a inteligência extraída em um arquivo JSON ("Cartucho") que pode ser reutilizado em outras LLMs ou para criação de flashcards (Anki).

## 🛠️ Arquitetura Técnica

Diferente de sistemas que realizam múltiplas consultas lentas, este Lab utiliza um **Prompt Monolítico de Cadeia de Pensamento (Chain-of-Thought)**:

1. **Motor:** `google/gemini-3-flash-preview` via OpenRouter.
2. **Lógica:** O modelo executa internamente a segmentação, tradução e análise etimológica em um único "passo cognitivo", garantindo máxima coerência entre os dados e baixíssima latência.
3. **Frontend:** Streamlit com injeção de CSS customizado para interatividade avançada.

## 📦 Como Rodar

1. **Prepare o Ambiente:**
```bash
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
pip install -r requirements.txt

```


2. **Configure sua Chave:**
Crie um arquivo `.env` na raiz e adicione:
```env
OPENROUTER_API_KEY=seu_token_aqui

```


3. **Inicie o Lab:**
```bash
streamlit run app.py

```



## 🎯 Objetivo Pragmático

O foco não é apenas traduzir, mas criar uma **base de dados semântica** para o Hunsrik. Cada cartucho gerado contribui para uma compreensão mais profunda das origens e da evolução do dialeto, servindo como uma ferramenta de preservação cultural e aprendizado acelerado.