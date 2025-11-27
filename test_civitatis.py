"""
Teste de web scraping na página da Civitatis - Torre Eiffel
"""

from tools import scrape_url_direct, parse_html_direct
import requests
import re
from bs4 import BeautifulSoup


def search_civitatis_torre_eiffel():
    """Busca produtos relacionados à Torre Eiffel na Civitatis"""
    
    # URL de busca da Civitatis para Torre Eiffel
    # Vou tentar a página de busca ou a página específica
    base_url = "https://www.civitatis.com"
    
    # Tentar diferentes URLs
    urls_to_try = [
        "https://www.civitatis.com/pt/paris/",
        "https://www.civitatis.com/pt/paris/?q=torre+eiffel",
        "https://www.civitatis.com/pt/paris/torre-eiffel/",
    ]
    
    search_url = None
    result = None
    
    # Tentar cada URL até uma funcionar
    for url in urls_to_try:
        print(f"🔄 Tentando: {url}")
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
                'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
                'Referer': 'https://www.google.com/',
            }
            response = requests.get(url, headers=headers, timeout=15, allow_redirects=True)
            if response.status_code == 200:
                search_url = url
                # Criar resultado manualmente
                result = {
                    'url': url,
                    'status_code': 200,
                    'html': response.text,
                    'success': True
                }
                break
        except Exception as e:
            print(f"   ❌ Erro: {e}")
            continue
    
    print("=" * 70)
    print("🔍 Buscando produtos da Torre Eiffel na Civitatis")
    print("=" * 70)
    
    if not result or not result.get('success'):
        print(f"\n❌ Erro ao acessar as páginas da Civitatis")
        print("💡 O site pode estar bloqueando requisições automatizadas.")
        print("   Tente usar uma biblioteca como Selenium para navegadores reais.")
        return
    
    print(f"\n✓ Página carregada: {search_url}\n")
    
    # Fazer parsing do HTML
    parsed = parse_html_direct(result['html'])
    result.update(parsed)
    
    print("✓ Parsing concluído!\n")
    print(f"📄 Título: {result.get('title', 'N/A')}\n")
    
    # Extrair informações específicas sobre produtos
    html = result.get('html', '')
    soup = BeautifulSoup(html, 'lxml')
    
    print("=" * 70)
    print("📦 PRODUTOS ENCONTRADOS")
    print("=" * 70)
    print()
    
    # Buscar cards de produtos/tours (ajustar seletores conforme a estrutura da página)
    # Vou tentar vários seletores comuns da Civitatis
    product_selectors = [
        '.activity-card',
        '.tour-card',
        '.product-card',
        '[class*="card"]',
        '[class*="activity"]',
        '[class*="tour"]',
        'article',
        '.item'
    ]
    
    products_found = []
    
    for selector in product_selectors:
        elements = soup.select(selector)
        if elements and len(elements) > 0:
            print(f"🔎 Encontrados {len(elements)} elementos com seletor: {selector}")
            products_found = elements[:10]  # Limitar a 10 primeiros
            break
    
    # Buscar especificamente por produtos relacionados à Torre Eiffel
    print("🔍 Buscando produtos relacionados à Torre Eiffel...\n")
    
    # Buscar no texto da página
    torre_eiffel_products = []
    
    # Buscar em headings
    for h2 in result.get('headings', {}).get('h2', []):
        if 'torre' in h2.lower() and 'eiffel' in h2.lower():
            # Encontrar o elemento H2 e seu container
            h2_elem = soup.find('h2', string=lambda text: text and 'torre' in text.lower() and 'eiffel' in text.lower())
            if h2_elem:
                # Procurar o card/pai mais próximo
                card = h2_elem.find_parent(['article', 'div', 'section'])
                if card:
                    torre_eiffel_products.append({
                        'title': h2,
                        'element': card
                    })
    
    # Buscar em links
    links = result.get('links', [])
    torre_eiffel_links = [
        link for link in links 
        if link.get('href') and (
            'torre' in link.get('text', '').lower() or 
            'eiffel' in link.get('text', '').lower()
        )
    ]
    
    if torre_eiffel_products or torre_eiffel_links:
        print(f"✓ Encontrados produtos relacionados à Torre Eiffel!\n")
        
        # Mostrar produtos encontrados nos headings
        if torre_eiffel_products:
            print("📦 Produtos encontrados:\n")
            for i, product in enumerate(torre_eiffel_products, 1):
                print(f"{i}. {product['title']}")
                # Tentar encontrar mais informações no elemento
                elem = product['element']
                link_elem = elem.find('a', href=True)
                if link_elem:
                    href = link_elem.get('href', '')
                    full_url = base_url + href if href.startswith('/') else (href if href.startswith('http') else base_url + '/' + href)
                    print(f"   🔗 {full_url}")
                print()
        
        # Mostrar links relacionados com mais detalhes
        if torre_eiffel_links:
            print(f"\n📋 PRODUTOS DA TORRE EIFFEL ({len(torre_eiffel_links)} encontrados):\n")
            for i, link in enumerate(torre_eiffel_links[:15], 1):
                href = link.get('href', '')
                text = link.get('text', '').strip()
                if text:
                    if href.startswith('/'):
                        full_url = base_url + href
                    elif href.startswith('http'):
                        full_url = href
                    else:
                        full_url = base_url + '/' + href
                    
                    # Limpar texto (remover números de avaliação que podem estar misturados)
                    clean_text = text.split('\n')[0].strip()
                    # Remover padrões como "8/ 102.489" ou "9,4/ 10223"
                    clean_text = re.sub(r'\d+[,\.]\d*\s*/\s*\d+[\.\d]*', '', clean_text)
                    clean_text = re.sub(r'\d+\s*/\s*\d+[\.\d]*', '', clean_text)
                    clean_text = re.sub(r'\s+', ' ', clean_text).strip()
                    # Limitar palavras
                    clean_text = ' '.join(clean_text.split()[:20])
                    
                    print(f"{i}. {clean_text}")
                    print(f"   🔗 {full_url}")
                    print()
    
    if not products_found and not torre_eiffel_products:
        # Se não encontrar com seletores específicos, buscar por texto relacionado
        print("🔍 Buscando por conteúdo relacionado à Torre Eiffel...\n")
        
        if torre_eiffel_links:
            print(f"✓ Encontrados {len(torre_eiffel_links)} links relacionados:\n")
            for i, link in enumerate(torre_eiffel_links[:15], 1):
                href = link.get('href', '')
                text = link.get('text', '').strip()
                if text:
                    # Garantir URL completa
                    if href.startswith('/'):
                        full_url = base_url + href
                    elif href.startswith('http'):
                        full_url = href
                    else:
                        full_url = base_url + '/' + href
                    
                    print(f"{i}. {text[:60]}")
                    print(f"   🔗 {full_url[:80]}")
                    print()
        else:
            print("⚠️  Não foram encontrados links específicos de produtos.")
            print("\n📋 Todos os links encontrados na página:\n")
            for i, link in enumerate(result.get('links', [])[:20], 1):
                text = link.get('text', '').strip()
                href = link.get('href', '')
                if text and href:
                    print(f"{i}. {text[:50]} -> {href[:60]}")
    else:
        # Processar produtos encontrados
        print(f"\n✓ Encontrados {len(products_found)} produtos:\n")
        for i, product in enumerate(products_found, 1):
            # Extrair título
            title_elem = product.find(['h2', 'h3', 'h4', '.title', '[class*="title"]'])
            title = title_elem.get_text(strip=True) if title_elem else "Sem título"
            
            # Extrair descrição
            desc_elem = product.find(['p', '.description', '[class*="desc"]'])
            description = desc_elem.get_text(strip=True)[:100] if desc_elem else "Sem descrição"
            
            # Extrair link
            link_elem = product.find('a', href=True)
            link = link_elem.get('href') if link_elem else None
            
            # Extrair preço (se disponível)
            price_elem = product.find(['.price', '[class*="price"]', '[class*="cost"]'])
            price = price_elem.get_text(strip=True) if price_elem else "Preço não disponível"
            
            print(f"{i}. {title}")
            if description and description != "Sem descrição":
                print(f"   📝 {description}...")
            if price and "não disponível" not in price.lower():
                print(f"   💰 {price}")
            if link:
                full_link = base_url + link if link.startswith('/') else link
                print(f"   🔗 {full_link}")
            print()
    
    # Resumo final
    print("=" * 70)
    print("📊 RESUMO")
    print("=" * 70)
    
    total_produtos = len(torre_eiffel_links) if torre_eiffel_links else 0
    print(f"\n✓ Total de produtos relacionados à Torre Eiffel encontrados: {total_produtos}")
    print(f"✓ Página analisada: {search_url}")
    print(f"✓ Título da página: {result.get('title', 'N/A')}")
    
    print("\n" + "=" * 70)
    print("✅ Scraping concluído com sucesso!")
    print("=" * 70)
    print("\n💡 Dica: Você pode acessar os links acima para ver mais detalhes")
    print("   sobre cada produto, incluindo preços e disponibilidade.")


if __name__ == "__main__":
    try:
        search_civitatis_torre_eiffel()
    except Exception as e:
        print(f"❌ Erro: {e}")
        import traceback
        traceback.print_exc()

