"""
Teste completo: Buscar produtos da Torre Eiffel e organizar em tabela
"""

from tools import scrape_url_direct, parse_html_direct
from tools.product_scraper import extract_product_details
from product_organizer_agent import ProductOrganizerAgent
import requests
import re
from bs4 import BeautifulSoup


def buscar_produtos_torre_eiffel():
    """Busca URLs de produtos relacionados à Torre Eiffel"""
    
    base_url = "https://www.civitatis.com"
    search_url = "https://www.civitatis.com/pt/paris/"
    
    print("=" * 80)
    print("🔍 FASE 1: Buscando produtos da Torre Eiffel na Civitatis")
    print("=" * 80)
    print()
    
    # Buscar página
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
        'Referer': 'https://www.google.com/',
    }
    
    try:
        response = requests.get(search_url, headers=headers, timeout=15, allow_redirects=True)
        if response.status_code != 200:
            print(f"❌ Erro ao acessar página: {response.status_code}")
            return []
        
        html = response.text
        soup = BeautifulSoup(html, 'lxml')
        
        # Buscar links relacionados à Torre Eiffel
        links = soup.find_all('a', href=True)
        torre_eiffel_urls = []
        
        for link in links:
            href = link.get('href', '')
            text = link.get_text(strip=True)
            
            # Verificar se é relacionado à Torre Eiffel
            if ('torre' in text.lower() and 'eiffel' in text.lower()) or \
               ('torre-eiffel' in href.lower() or 'torre_eiffel' in href.lower()):
                
                # Garantir URL completa
                if href.startswith('/'):
                    full_url = base_url + href
                elif href.startswith('http'):
                    full_url = href
                else:
                    full_url = base_url + '/' + href
                
                # Evitar duplicatas
                if full_url not in torre_eiffel_urls and 'civitatis.com' in full_url:
                    torre_eiffel_urls.append(full_url)
        
        print(f"✓ Encontradas {len(torre_eiffel_urls)} URLs de produtos relacionados à Torre Eiffel\n")
        
        # Mostrar URLs encontradas
        for i, url in enumerate(torre_eiffel_urls[:10], 1):
            print(f"  {i}. {url}")
        
        if len(torre_eiffel_urls) > 10:
            print(f"  ... e mais {len(torre_eiffel_urls) - 10} URLs")
        
        print()
        return torre_eiffel_urls[:15]  # Limitar a 15 produtos para teste
        
    except Exception as e:
        print(f"❌ Erro: {e}")
        import traceback
        traceback.print_exc()
        return []


def main():
    """Função principal"""
    print("\n" + "=" * 80)
    print("🚀 AGENTE DE WEB SCRAPING - PRODUTOS TORRE EIFFEL (CIVITATIS)")
    print("=" * 80)
    print()
    
    # Fase 1: Buscar URLs dos produtos
    product_urls = buscar_produtos_torre_eiffel()
    
    if not product_urls:
        print("❌ Nenhum produto encontrado. Encerrando.")
        return
    
    print()
    print("=" * 80)
    print("📦 FASE 2: Coletando informações detalhadas dos produtos")
    print("=" * 80)
    print()
    
    # Fase 2: Usar o agente organizador para coletar informações
    organizer = ProductOrganizerAgent()
    # Delay de 3 segundos entre requisições para evitar bloqueios
    products = organizer.collect_products(product_urls, delay_between_requests=3.0)
    
    if not products:
        print("❌ Nenhum produto coletado com sucesso.")
        return
    
    print()
    print("=" * 80)
    print("📊 FASE 3: Organizando produtos em tabela")
    print("=" * 80)
    print()
    
    # Fase 3: Organizar em tabela
    df = organizer.organize_to_table(products)
    
    # Exibir tabela
    organizer.display_table(df)
    
    # Exportar para CSV
    print()
    print("=" * 80)
    print("💾 Exportando dados...")
    print("=" * 80)
    print()
    
    organizer.export_to_csv()
    
    print()
    print("=" * 80)
    print("✅ Processo concluído com sucesso!")
    print("=" * 80)
    print()
    print("💡 Os dados foram salvos em um arquivo CSV.")
    print("   Você pode abrir o arquivo no Excel ou Google Sheets para análise.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Processo interrompido pelo usuário.")
    except Exception as e:
        print(f"\n❌ Erro: {e}")
        import traceback
        traceback.print_exc()

