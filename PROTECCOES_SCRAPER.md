# Proteções Implementadas no Agente de Web Scraping

Este documento descreve todas as proteções implementadas para evitar erros e bloqueios durante o web scraping.

## 🛡️ Camadas de Proteção

### 1. **Rotação de User-Agents**
- O sistema usa uma lista de 5 User-Agents diferentes
- Rotaciona aleatoriamente entre requisições
- Simula diferentes navegadores (Chrome, Safari, Firefox) e sistemas operacionais

### 2. **Headers Realistas**
- Headers completos simulando navegador real
- Inclui: Accept, Accept-Language, Accept-Encoding, Connection, etc.
- Referer configurado para parecer tráfego orgânico

### 3. **Retry com Backoff Exponencial**
- Até 3 tentativas por URL
- Delay aumenta exponencialmente: 2^attempt segundos
- Delay aleatório adicional para parecer mais humano

### 4. **Delays Entre Requisições**
- Delay configurável entre requisições (padrão: 3 segundos)
- Variação aleatória de -0.5 a +1.0 segundos
- Mínimo de 1 segundo garantido

### 5. **Session Persistente**
- Usa `requests.Session()` para manter cookies
- Headers são mantidos entre requisições
- Simula comportamento de navegador real

### 6. **Validação de Conteúdo**
- Verifica se o conteúdo HTML é válido
- Detecta páginas de erro/bloqueio
- Aceita conteúdo mesmo que suspeito na última tentativa

### 7. **Tratamento de Erros Específicos**

#### Erro 406 (Not Acceptable)
- Detecta bloqueio do servidor
- Rotaciona User-Agent
- Adiciona delay extra (3-6 segundos)
- Tenta novamente até 3 vezes

#### Erro 429 (Rate Limit)
- Detecta limite de requisições
- Lê header `Retry-After` se disponível
- Aguarda tempo apropriado antes de retentar

#### Timeout
- Timeout configurado para 20 segundos
- Retenta automaticamente em caso de timeout

#### Erro de Conexão
- Detecta problemas de rede
- Aguarda 2-5 segundos antes de retentar

### 8. **HTTPAdapter com Retry Strategy**
- Configuração automática de retry para erros HTTP
- Retry para códigos: 429, 500, 502, 503, 504
- Backoff factor configurado

## 📊 Estatísticas e Monitoramento

O sistema fornece feedback em tempo real:
- Progresso de cada requisição
- Tentativas e erros
- Resumo final com sucessos e falhas

## ⚙️ Configurações Ajustáveis

```python
# Delay entre requisições
organizer.collect_products(urls, delay_between_requests=3.0)

# Número de tentativas
scraper.fetch_with_protection(url, max_retries=3)
```

## 🚀 Como Usar

```python
from tools import get_protected_scraper
from product_organizer_agent import ProductOrganizerAgent

# O scraper protegido é usado automaticamente
organizer = ProductOrganizerAgent()
products = organizer.collect_products(urls, delay_between_requests=3.0)
```

## ⚠️ Limitações

Alguns sites têm proteções muito agressivas que podem bloquear mesmo com todas as proteções:
- Cloudflare
- CAPTCHA
- Verificação de JavaScript
- Análise de comportamento

Para esses casos, considere usar:
- Selenium (navegador real)
- Proxies rotativos
- APIs oficiais quando disponíveis

## 📝 Notas

- O sistema é mais lento intencionalmente para evitar bloqueios
- Aumentar o delay entre requisições reduz erros mas aumenta tempo total
- Alguns produtos podem falhar mesmo com todas as proteções ativas

