"""
Ferramentas para extrair informações detalhadas de produtos da Civitatis
"""

import re
from bs4 import BeautifulSoup
from typing import Dict, Optional, List
from tools.protected_scraper import get_protected_scraper


def extract_product_details(url: str) -> Dict[str, any]:
    """
    Extrai informações detalhadas de um produto da Civitatis.
    
    Args:
        url: URL do produto na Civitatis
        
    Returns:
        Dicionário com informações do produto
    """
    base_url = "https://www.civitatis.com"
    
    # Garantir URL completa
    if url.startswith('/'):
        full_url = base_url + url
    elif not url.startswith('http'):
        full_url = base_url + '/' + url
    else:
        full_url = url
    
    # Usar scraper protegido
    scraper = get_protected_scraper()
    webpage = scraper.fetch_with_protection(full_url, max_retries=3)
    
    if not webpage.get('success'):
        return {
            'url': full_url,
            'success': False,
            'error': webpage.get('error', 'Erro desconhecido')
        }
    
    html = webpage['html']
    soup = BeautifulSoup(html, 'lxml')
    
    # Extrair informações
    product_info = {
        'url': full_url,
        'success': True,
        'nome': None,
        'descricao': None,
        'descricao_completa': None,
        'idioma': [],
        'preco': None,
        'preco_original': None,
        'detalhes': {},
        'avaliacao': None,
        'num_avaliacoes': None,
        'duracao': None,
        'cancelamento': None,
        'inclui': [],
        'nao_inclui': []
    }
    
    # 1. Nome do produto
    title_elem = soup.find('h1') or soup.find('title')
    if title_elem:
        product_info['nome'] = title_elem.get_text(strip=True)
        # Limpar título (remover " - Civitatis" ou similar)
        product_info['nome'] = re.sub(r'\s*-\s*Civitatis.*$', '', product_info['nome'], flags=re.IGNORECASE)
    
    # 2. Descrição
    # Buscar em vários lugares comuns
    desc_selectors = [
        '.description',
        '.product-description',
        '[class*="description"]',
        '[class*="desc"]',
        'meta[name="description"]',
        '.summary',
        '.overview'
    ]
    
    for selector in desc_selectors:
        desc_elem = soup.select_one(selector)
        if desc_elem:
            if desc_elem.name == 'meta':
                product_info['descricao'] = desc_elem.get('content', '').strip()
            else:
                product_info['descricao'] = desc_elem.get_text(strip=True)
            if product_info['descricao']:
                break
    
    # Descrição completa (todo o texto principal)
    main_content = soup.find('main') or soup.find('article') or soup.find('body')
    if main_content:
        # Remover scripts e styles
        for script in main_content(["script", "style", "nav", "footer", "header"]):
            script.decompose()
        full_text = main_content.get_text(separator=' ', strip=True)
        # Limitar tamanho
        product_info['descricao_completa'] = ' '.join(full_text.split()[:500])
    
    # 3. Idioma
    # Buscar por "Idioma", "Language", etc.
    language_keywords = ['idioma', 'language', 'língua']
    for keyword in language_keywords:
        # Buscar em labels, spans, divs
        lang_elem = soup.find(string=re.compile(keyword, re.IGNORECASE))
        if lang_elem:
            parent = lang_elem.find_parent()
            if parent:
                # Buscar próximo elemento ou texto
                lang_text = parent.get_text()
                # Extrair idiomas (português, espanhol, inglês, etc.)
                languages = re.findall(r'\b(português|espanhol|inglês|francês|italiano|alemão|chinês|japonês)\b', 
                                      lang_text, re.IGNORECASE)
                if languages:
                    product_info['idioma'] = list(set([l.lower() for l in languages]))
                    break
    
    # Buscar em elementos com classe relacionada a idioma
    lang_containers = soup.find_all(['div', 'span'], class_=re.compile(r'language|idioma', re.IGNORECASE))
    for container in lang_containers:
        text = container.get_text()
        languages = re.findall(r'\b(português|espanhol|inglês|francês|italiano|alemão)\b', 
                              text, re.IGNORECASE)
        if languages:
            product_info['idioma'] = list(set([l.lower() for l in languages]))
            break
    
    # 4. Preço - Buscar de forma mais robusta
    price_patterns = [
        r'€\s*(\d+[.,]\d+)',  # Euro
        r'R\$\s*(\d+[.,]\d+)',  # Real brasileiro
        r'(\d+[.,]\d+)\s*€',  # Euro no final
        r'(\d+[.,]\d+)\s*R\$',  # Real no final
        r'price["\']?\s*:\s*["\']?(\d+[.,]\d+)',  # JSON price
    ]
    
    # Buscar em elementos específicos primeiro
    price_selectors = [
        '[class*="price"]',
        '[class*="cost"]',
        '[class*="amount"]',
        '[data-price]',
        '.price-value',
        '.final-price',
        '.current-price',
        '[itemprop="price"]'
    ]
    
    price_found = False
    for selector in price_selectors:
        price_elems = soup.select(selector)
        for price_elem in price_elems:
            price_text = price_elem.get_text(strip=True)
            # Limpar texto
            price_text = re.sub(r'\s+', ' ', price_text)
            
            # Tentar extrair preço com padrões
            for pattern in price_patterns:
                match = re.search(pattern, price_text, re.IGNORECASE)
                if match:
                    product_info['preco'] = match.group(0).strip()
                    price_found = True
                    break
            
            if price_found:
                break
        
        if price_found:
            break
    
    # Se não encontrou, buscar no texto completo
    if not price_found:
        body_text = soup.get_text()
        for pattern in price_patterns:
            match = re.search(pattern, body_text, re.IGNORECASE)
            if match:
                product_info['preco'] = match.group(0).strip()
                break
    
    # Buscar preço original (riscado)
    original_price_elem = soup.find(['span', 'div'], class_=re.compile(r'original|old|before', re.IGNORECASE))
    if original_price_elem:
        product_info['preco_original'] = original_price_elem.get_text(strip=True)
    
    # 5. Detalhes
    # Buscar seções de detalhes
    details = {}
    
    # Duração
    duration_keywords = ['duração', 'duration', 'tempo']
    for keyword in duration_keywords:
        duration_elem = soup.find(string=re.compile(keyword, re.IGNORECASE))
        if duration_elem:
            parent = duration_elem.find_parent()
            if parent:
                duration_text = parent.get_text()
                duration_match = re.search(r'(\d+)\s*(hora|hour|minuto|minute|dia|day)', duration_text, re.IGNORECASE)
                if duration_match:
                    details['duracao'] = duration_match.group(0)
                    product_info['duracao'] = duration_match.group(0)
    
    # Cancelamento
    cancel_keywords = ['cancelamento', 'cancellation', 'cancelar']
    for keyword in cancel_keywords:
        cancel_elem = soup.find(string=re.compile(keyword, re.IGNORECASE))
        if cancel_elem:
            parent = cancel_elem.find_parent()
            if parent:
                cancel_text = parent.get_text()
                if 'grátis' in cancel_text.lower() or 'free' in cancel_text.lower():
                    details['cancelamento'] = 'Cancelamento grátis'
                else:
                    details['cancelamento'] = cancel_text[:100]
                product_info['cancelamento'] = details['cancelamento']
                break
    
    # O que inclui
    includes_keywords = ['inclui', 'include', 'incluído', 'incluídas']
    for keyword in includes_keywords:
        includes_elem = soup.find(string=re.compile(keyword, re.IGNORECASE))
        if includes_elem:
            parent = includes_elem.find_parent()
            if parent:
                # Buscar lista
                list_items = parent.find_all('li')
                if list_items:
                    product_info['inclui'] = [li.get_text(strip=True) for li in list_items[:10]]
                break
    
    # O que não inclui
    excludes_keywords = ['não inclui', 'não incluído', 'not included', 'exclui']
    for keyword in excludes_keywords:
        excludes_elem = soup.find(string=re.compile(keyword, re.IGNORECASE))
        if excludes_elem:
            parent = excludes_elem.find_parent()
            if parent:
                list_items = parent.find_all('li')
                if list_items:
                    product_info['nao_inclui'] = [li.get_text(strip=True) for li in list_items[:10]]
                break
    
    # Avaliação
    rating_elem = soup.find(['span', 'div'], class_=re.compile(r'rating|score|avaliação', re.IGNORECASE))
    if rating_elem:
        rating_text = rating_elem.get_text()
        rating_match = re.search(r'(\d+[,.]?\d*)', rating_text)
        if rating_match:
            product_info['avaliacao'] = rating_match.group(1)
    
    # Número de avaliações
    reviews_elem = soup.find(string=re.compile(r'\d+\s*(opinião|review|avaliação)', re.IGNORECASE))
    if reviews_elem:
        num_match = re.search(r'(\d+)', reviews_elem)
        if num_match:
            product_info['num_avaliacoes'] = num_match.group(1)
    
    product_info['detalhes'] = details
    
    return product_info

