"""
Agente de Web Scraping usando Agno
"""

from agno.agent.agent import Agent
from tools.web_scraping_tools import (
    fetch_webpage,
    parse_html,
    scrape_url,
    extract_text_from_html,
    find_elements_by_class
)


def create_scraping_agent(model: str = None) -> Agent:
    """
    Cria um agente de web scraping configurado.
    
    Args:
        model: Nome do modelo de IA a ser usado (ex: 'openai/gpt-4')
              Se None, o agente será criado sem modelo (apenas tools)
    
    Returns:
        Agent configurado para web scraping
    """
    # Ferramentas de web scraping
    tools = [
        fetch_webpage,
        parse_html,
        scrape_url,
        extract_text_from_html,
        find_elements_by_class
    ]
    
    # Instruções para o agente
    instructions = [
        "Você é um agente especializado em web scraping.",
        "Use as ferramentas disponíveis para buscar e extrair informações de páginas web.",
        "Sempre valide URLs antes de fazer requisições.",
        "Extraia informações de forma estruturada e organizada.",
        "Se encontrar erros, informe claramente o que aconteceu.",
        "Resuma os dados extraídos de forma clara e útil."
    ]
    
    agent = Agent(
        name="Agente de Web Scraping",
        description="Agente especializado em buscar e extrair dados de páginas web",
        instructions=instructions,
        tools=tools,
        model=model  # Pode ser None se não tiver API key configurada
    )
    
    return agent


if __name__ == "__main__":
    # Exemplo de uso básico (sem modelo de IA)
    print("Criando agente de web scraping...")
    agent = create_scraping_agent()
    print(f"✓ Agente criado: {agent.name}")
    print(f"  Ferramentas disponíveis: {len(agent.tools)}")
    
    # Para usar com modelo de IA, descomente e configure:
    # import os
    # os.environ['OPENAI_API_KEY'] = 'sua-chave-aqui'
    # agent = create_scraping_agent(model='openai/gpt-4')
    # response = agent.run("Faça scraping da página https://example.com")

