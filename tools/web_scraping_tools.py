"""
Ferramentas de Web Scraping para o agente Agno
"""

import requests
from bs4 import BeautifulSoup
from typing import Optional, Dict, List
from agno.tools import tool


# Funções auxiliares (sem decorator) para uso direto
def _fetch_webpage(url: str) -> Dict[str, any]:
    """
    Busca o conteúdo HTML de uma página web.
    
    Args:
        url: A URL da página web a ser buscada
        
    Returns:
        Um dicionário com o conteúdo HTML e informações da página
    """
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'none',
            'Cache-Control': 'max-age=0'
        }
        response = requests.get(url, headers=headers, timeout=15, allow_redirects=True)
        response.raise_for_status()
        
        return {
            'url': url,
            'status_code': response.status_code,
            'html': response.text,
            'content_type': response.headers.get('Content-Type', ''),
            'success': True
        }
    except requests.exceptions.RequestException as e:
        return {
            'url': url,
            'success': False,
            'error': str(e)
        }


# Versão com decorator para o agente
@tool
def fetch_webpage(url: str) -> Dict[str, any]:
    """Busca o conteúdo HTML de uma página web."""
    return _fetch_webpage(url)


def _parse_html(html: str, selector: Optional[str] = None) -> Dict[str, any]:
    """
    Faz o parsing do HTML e extrai informações.
    
    Args:
        html: O conteúdo HTML a ser parseado
        selector: Seletor CSS opcional para filtrar elementos específicos
        
    Returns:
        Um dicionário com os dados extraídos
    """
    try:
        soup = BeautifulSoup(html, 'lxml')
        
        result = {
            'title': soup.title.string if soup.title else None,
            'headings': {
                'h1': [h.get_text(strip=True) for h in soup.find_all('h1')],
                'h2': [h.get_text(strip=True) for h in soup.find_all('h2')],
                'h3': [h.get_text(strip=True) for h in soup.find_all('h3')],
            },
            'links': [{'text': a.get_text(strip=True), 'href': a.get('href')} 
                     for a in soup.find_all('a', href=True)],
            'images': [{'alt': img.get('alt', ''), 'src': img.get('src')} 
                      for img in soup.find_all('img', src=True)],
            'paragraphs': [p.get_text(strip=True) for p in soup.find_all('p')],
            'success': True
        }
        
        # Se um seletor foi fornecido, adicionar elementos filtrados
        if selector:
            elements = soup.select(selector)
            result['selected_elements'] = [
                {'text': el.get_text(strip=True), 'html': str(el)} 
                for el in elements
            ]
        
        return result
    except Exception as e:
        return {
            'success': False,
            'error': str(e)
        }


@tool
def parse_html(html: str, selector: Optional[str] = None) -> Dict[str, any]:
    """Faz o parsing do HTML e extrai informações."""
    return _parse_html(html, selector)


def _scrape_url(url: str, selector: Optional[str] = None) -> Dict[str, any]:
    """
    Função combinada que busca e faz parsing de uma URL.
    
    Args:
        url: A URL da página web
        selector: Seletor CSS opcional para filtrar elementos específicos
        
    Returns:
        Um dicionário com os dados extraídos da página
    """
    # Buscar a página (usando versão sem decorator)
    webpage = _fetch_webpage(url)
    
    if not webpage.get('success'):
        return webpage
    
    # Fazer parsing do HTML (usando versão sem decorator)
    parsed = _parse_html(webpage['html'], selector)
    
    # Combinar resultados
    result = {
        'url': url,
        'status_code': webpage['status_code'],
        **parsed
    }
    
    return result


@tool
def scrape_url(url: str, selector: Optional[str] = None) -> Dict[str, any]:
    """Função combinada que busca e faz parsing de uma URL."""
    return _scrape_url(url, selector)


def _extract_text_from_html(html: str) -> str:
    """
    Extrai apenas o texto de um HTML, removendo todas as tags.
    
    Args:
        html: O conteúdo HTML
        
    Returns:
        Texto limpo extraído do HTML
    """
    try:
        soup = BeautifulSoup(html, 'lxml')
        # Remover scripts e styles
        for script in soup(["script", "style"]):
            script.decompose()
        return soup.get_text(separator=' ', strip=True)
    except Exception as e:
        return f"Erro ao extrair texto: {str(e)}"


@tool
def extract_text_from_html(html: str) -> str:
    """Extrai apenas o texto de um HTML, removendo todas as tags."""
    return _extract_text_from_html(html)


def _find_elements_by_class(html: str, class_name: str) -> List[Dict[str, str]]:
    """
    Encontra elementos HTML por classe CSS.
    
    Args:
        html: O conteúdo HTML
        class_name: Nome da classe CSS
        
    Returns:
        Lista de elementos encontrados
    """
    try:
        soup = BeautifulSoup(html, 'lxml')
        elements = soup.find_all(class_=class_name)
        return [
            {
                'tag': el.name,
                'text': el.get_text(strip=True),
                'html': str(el)
            }
            for el in elements
        ]
    except Exception as e:
        return [{'error': str(e)}]


@tool
def find_elements_by_class(html: str, class_name: str) -> List[Dict[str, str]]:
    """Encontra elementos HTML por classe CSS."""
    return _find_elements_by_class(html, class_name)


# Exportar versões para uso direto (sem decorator)
scrape_url_direct = _scrape_url
fetch_webpage_direct = _fetch_webpage
parse_html_direct = _parse_html
extract_text_direct = _extract_text_from_html
find_elements_direct = _find_elements_by_class

