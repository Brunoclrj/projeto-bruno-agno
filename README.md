# 🚀 Agente de Web Scraping - Civitatis.com.br

Agente especializado em fazer scraping de produtos do site **Civitatis.com.br**, extraindo informações detalhadas e organizando em tabelas estruturadas.

## 📋 O que este projeto faz?

Este agente:
- 🔍 Busca produtos na Civitatis.com.br
- 📦 Extrai informações detalhadas (nome, descrição, preço, idioma, avaliações, etc.)
- 📊 Organiza tudo em tabelas estruturadas
- 💾 Exporta dados para CSV/Excel
- 🛡️ Protegido contra bloqueios com múltiplas estratégias

## 🎯 Foco

**Este agente é especializado APENAS no site Civitatis.com.br**. Para outros sites, crie uma nova versão do projeto.

## 📁 Estrutura do Projeto

```
projeto_bruno_agno/
├── main.py                      # Exemplo básico
├── test_civitatis_completo.py   # Script principal para usar
├── product_organizer_agent.py    # Agente organizador
├── web_scraping_agent.py        # Agente de scraping
├── tools/
│   ├── web_scraping_tools.py    # Ferramentas básicas
│   ├── product_scraper.py        # Extrator de produtos
│   └── protected_scraper.py      # Scraper protegido
├── requirements.txt              # Dependências
├── README.md                    # Este arquivo
├── GUIA_USO.md                  # Guia passo a passo para leigos
└── .gitignore                   # Arquivos ignorados pelo Git
```

## 🚀 Como Usar (Guia Rápido)

### 1. Abrir o Terminal

- **Mac**: Pressione `Cmd + Espaço`, digite "Terminal" e pressione Enter
- **Windows**: Pressione `Win + R`, digite "cmd" e pressione Enter

### 2. Navegar até o Projeto

```bash
cd ~/projeto_bruno_agno
```

### 3. Ativar o Ambiente Virtual

```bash
source venv/bin/activate
```

Você verá `(venv)` no início da linha, indicando que está ativo.

### 4. Executar o Agente

```bash
python test_civitatis_completo.py
```

O agente irá:
1. Buscar produtos da Torre Eiffel na Civitatis
2. Coletar informações detalhadas
3. Organizar em tabela
4. Salvar em CSV

## 📖 Guia Completo

Para instruções detalhadas passo a passo, consulte o arquivo **`GUIA_USO.md`**.

## 🔧 Requisitos

- Python 3.8 ou superior
- Conexão com internet
- **❌ NÃO precisa de chave de API de LLM!**
  - Funciona 100% sem OpenAI, Anthropic ou qualquer outra API
  - Usa apenas web scraping tradicional
  - Veja `SEM_LLM_NECESSARIO.md` para mais detalhes

## 📦 Dependências

Todas as dependências estão em `requirements.txt` e são instaladas automaticamente quando você cria o ambiente virtual.

## 🛡️ Proteções Implementadas

O agente possui múltiplas camadas de proteção:
- Rotação de User-Agents
- Delays entre requisições
- Retry automático com backoff exponencial
- Validação de conteúdo
- Tratamento de erros específicos

Veja `PROTECCOES_SCRAPER.md` para detalhes.

## 📝 Exemplo de Uso

```python
from product_organizer_agent import ProductOrganizerAgent

# Lista de URLs de produtos da Civitatis
urls = [
    "https://www.civitatis.com/pt/paris/ingresso-torre-eiffel/",
    "https://www.civitatis.com/pt/paris/tour-paris-cruzeiro-torre-eiffel/"
]

# Criar agente e coletar produtos
organizer = ProductOrganizerAgent()
products = organizer.collect_products(urls)

# Organizar em tabela
df = organizer.organize_to_table(products)

# Exibir
organizer.display_table(df)

# Exportar
organizer.export_to_csv("produtos.csv")
```

## ⚠️ Avisos

- O scraping deve ser feito de forma ética e respeitando os termos de uso do site
- Alguns produtos podem falhar devido a proteções anti-bot do site
- O processo pode ser lento intencionalmente para evitar bloqueios

## 📄 Licença

Este projeto é para uso pessoal/educacional.

## 🤝 Contribuições

Este é um projeto pessoal focado na Civitatis.com.br.
