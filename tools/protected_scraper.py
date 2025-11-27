"""
Scraper protegido com múltiplas estratégias anti-bloqueio
"""

import requests
import time
import random
from typing import Dict, Optional
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import re


class ProtectedScraper:
    """
    Classe para fazer scraping protegido com múltiplas estratégias anti-bloqueio.
    """
    
    def __init__(self):
        self.session = requests.Session()
        self.user_agents = [
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0'
        ]
        
        # Configurar retry strategy
        retry_strategy = Retry(
            total=3,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["GET", "POST"]
        )
        
        adapter = HTTPAdapter(max_retries=retry_strategy)
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)
        
        # Headers base
        self._update_headers()
    
    def _update_headers(self):
        """Atualiza os headers com um User-Agent aleatório"""
        user_agent = random.choice(self.user_agents)
        
        self.session.headers.update({
            'User-Agent': user_agent,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'none',
            'Sec-Fetch-User': '?1',
            'Cache-Control': 'max-age=0',
            'DNT': '1',
            'Referer': 'https://www.google.com/'
        })
    
    def _random_delay(self, min_seconds: float = 1.0, max_seconds: float = 3.0):
        """Adiciona um delay aleatório entre requisições"""
        delay = random.uniform(min_seconds, max_seconds)
        time.sleep(delay)
    
    def fetch_with_protection(self, url: str, max_retries: int = 3) -> Dict:
        """
        Busca uma URL com múltiplas camadas de proteção.
        
        Args:
            url: URL a ser buscada
            max_retries: Número máximo de tentativas
            
        Returns:
            Dicionário com resultado da requisição
        """
        for attempt in range(max_retries):
            try:
                # Delay antes da requisição (exceto na primeira tentativa)
                if attempt > 0:
                    # Backoff exponencial: 2^attempt segundos
                    delay = (2 ** attempt) + random.uniform(0, 1)
                    print(f"    ⏳ Aguardando {delay:.1f}s antes de tentar novamente...")
                    time.sleep(delay)
                    # Rotacionar User-Agent
                    self._update_headers()
                else:
                    # Delay aleatório normal na primeira tentativa
                    self._random_delay(1.5, 3.0)
                
                # Fazer requisição
                response = self.session.get(
                    url,
                    timeout=20,
                    allow_redirects=True,
                    verify=True
                )
                
                # Verificar status code
                if response.status_code == 200:
                    # Verificar se o conteúdo parece válido
                    if self._is_valid_content(response.text):
                        return {
                            'url': url,
                            'status_code': response.status_code,
                            'html': response.text,
                            'content_type': response.headers.get('Content-Type', ''),
                            'success': True
                        }
                    else:
                        # Se o conteúdo parece inválido mas tem status 200, 
                        # pode ser uma página de bloqueio sutil - tentar novamente
                        print(f"    ⚠️  Conteúdo suspeito detectado (tentativa {attempt + 1}/{max_retries})")
                        if attempt < max_retries - 1:
                            # Mudar User-Agent e tentar novamente
                            self._update_headers()
                            time.sleep(random.uniform(2, 4))
                            continue
                        else:
                            # Na última tentativa, aceitar mesmo que suspeito
                            print(f"    ⚠️  Aceitando conteúdo apesar de suspeito (última tentativa)")
                            return {
                                'url': url,
                                'status_code': response.status_code,
                                'html': response.text,
                                'content_type': response.headers.get('Content-Type', ''),
                                'success': True,
                                'warning': 'Conteúdo pode estar incompleto'
                            }
                
                elif response.status_code == 406:
                    print(f"    ⚠️  Erro 406 - Bloqueado pelo servidor (tentativa {attempt + 1}/{max_retries})")
                    if attempt < max_retries - 1:
                        # Tentar com headers diferentes
                        self._update_headers()
                        # Adicionar mais delay para erro 406
                        time.sleep(random.uniform(3, 6))
                        continue
                
                elif response.status_code == 429:
                    # Rate limit - esperar mais tempo
                    wait_time = int(response.headers.get('Retry-After', 10)) + random.uniform(0, 5)
                    print(f"    ⚠️  Rate limit detectado. Aguardando {wait_time:.1f}s...")
                    time.sleep(wait_time)
                    if attempt < max_retries - 1:
                        continue
                
                else:
                    print(f"    ⚠️  Status {response.status_code} (tentativa {attempt + 1}/{max_retries})")
                    if attempt < max_retries - 1:
                        continue
                
                # Se chegou aqui, falhou
                return {
                    'url': url,
                    'status_code': response.status_code,
                    'success': False,
                    'error': f'HTTP {response.status_code}'
                }
                
            except requests.exceptions.Timeout:
                print(f"    ⚠️  Timeout (tentativa {attempt + 1}/{max_retries})")
                if attempt < max_retries - 1:
                    continue
                return {
                    'url': url,
                    'success': False,
                    'error': 'Timeout'
                }
            
            except requests.exceptions.ConnectionError as e:
                print(f"    ⚠️  Erro de conexão (tentativa {attempt + 1}/{max_retries}): {str(e)[:50]}")
                if attempt < max_retries - 1:
                    time.sleep(random.uniform(2, 5))
                    continue
                return {
                    'url': url,
                    'success': False,
                    'error': f'Connection error: {str(e)[:100]}'
                }
            
            except Exception as e:
                print(f"    ⚠️  Erro inesperado (tentativa {attempt + 1}/{max_retries}): {str(e)[:50]}")
                if attempt < max_retries - 1:
                    time.sleep(random.uniform(1, 3))
                    continue
                return {
                    'url': url,
                    'success': False,
                    'error': str(e)[:200]
                }
        
        # Se todas as tentativas falharam
        return {
            'url': url,
            'success': False,
            'error': f'Falhou após {max_retries} tentativas'
        }
    
    def _is_valid_content(self, html: str) -> bool:
        """
        Verifica se o conteúdo HTML parece válido (não é uma página de erro ou bloqueio).
        
        Args:
            html: Conteúdo HTML
            
        Returns:
            True se o conteúdo parece válido
        """
        if not html or len(html) < 100:
            return False
        
        html_lower = html.lower()
        
        # Verificar se é uma página de erro/bloqueio explícita
        strong_error_indicators = [
            'access denied',
            'you have been blocked',
            'cloudflare',
            'captcha',
            'bot detection',
            'please enable javascript',
            'checking your browser'
        ]
        
        for indicator in strong_error_indicators:
            if indicator in html_lower:
                return False
        
        # Verificar se tem conteúdo útil (tags HTML comuns)
        useful_indicators = [
            '<html',
            '<body',
            '<div',
            '<h1',
            '<h2',
            '<p>',
            '<main',
            '<article',
            '<section'
        ]
        
        has_useful_content = any(indicator in html_lower for indicator in useful_indicators)
        
        # Se tem conteúdo útil e não tem indicadores de erro fortes, considerar válido
        # Mesmo que tenha "not acceptable" no texto, pode ser parte do conteúdo normal
        return has_useful_content
    
    def close(self):
        """Fecha a sessão"""
        self.session.close()


# Instância global (singleton)
_scraper_instance = None

def get_protected_scraper() -> ProtectedScraper:
    """Retorna uma instância do scraper protegido"""
    global _scraper_instance
    if _scraper_instance is None:
        _scraper_instance = ProtectedScraper()
    return _scraper_instance

