"""
Projeto Bruno Agno
Arquivo principal do projeto - Agente de Web Scraping
"""

from web_scraping_agent import create_scraping_agent
from tools.web_scraping_tools import scrape_url_direct


def main():
    """Função principal"""
    print("=" * 60)
    print("🚀 Projeto Bruno Agno - Agente de Web Scraping")
    print("=" * 60)
    print()
    
    # Criar o agente de web scraping
    print("📦 Criando agente de web scraping...")
    try:
        agent = create_scraping_agent()
        print(f"✓ Agente criado: {agent.name}")
        print(f"✓ Ferramentas disponíveis: {len(agent.tools)}")
        print()
        
        # Exemplo prático de uso das ferramentas diretamente
        print("=" * 60)
        print("📊 Exemplo: Fazendo scraping de uma página web")
        print("=" * 60)
        print()
        
        # Exemplo com uma URL de teste
        test_url = "https://example.com"
        print(f"🌐 Fazendo scraping de: {test_url}")
        print()
        
        result = scrape_url_direct(test_url)
        
        if result.get('success'):
            print("✓ Scraping realizado com sucesso!")
            print()
            print("📄 Informações extraídas:")
            print(f"   Título: {result.get('title', 'N/A')}")
            print(f"   Headings H1: {len(result.get('headings', {}).get('h1', []))}")
            print(f"   Links encontrados: {len(result.get('links', []))}")
            print(f"   Imagens encontradas: {len(result.get('images', []))}")
            print(f"   Parágrafos: {len(result.get('paragraphs', []))}")
            print()
            
            # Mostrar alguns links como exemplo
            if result.get('links'):
                print("🔗 Primeiros 3 links encontrados:")
                for i, link in enumerate(result['links'][:3], 1):
                    print(f"   {i}. {link.get('text', 'Sem texto')[:50]} -> {link.get('href', 'N/A')[:50]}")
        else:
            print(f"⚠️  Erro: {result.get('error', 'Erro desconhecido')}")
        
        print()
        print("=" * 60)
        print("💡 Como usar o agente com IA (requer API key):")
        print("=" * 60)
        print("""
# 1. Configure sua API key:
import os
os.environ['OPENAI_API_KEY'] = 'sua-chave-aqui'

# 2. Crie o agente com modelo:
agent = create_scraping_agent(model='openai/gpt-4')

# 3. Use o agente para fazer scraping:
response = agent.run("Faça scraping da página https://example.com e me diga o título e os principais links")

print(response.content)
        """)
        
    except Exception as e:
        print(f"⚠️  Erro: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

