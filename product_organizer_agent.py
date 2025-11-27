"""
Agente Organizador - Responsável por coletar e organizar informações de produtos
"""

from typing import List, Dict
from tools.product_scraper import extract_product_details
import pandas as pd
from datetime import datetime


class ProductOrganizerAgent:
    """
    Agente responsável por organizar informações de produtos em formato tabular.
    """
    
    def __init__(self):
        self.products = []
    
    def collect_products(self, product_urls: List[str], delay_between_requests: float = 2.0) -> List[Dict]:
        """
        Coleta informações detalhadas de uma lista de URLs de produtos.
        
        Args:
            product_urls: Lista de URLs dos produtos
            delay_between_requests: Delay em segundos entre requisições (padrão: 2.0)
            
        Returns:
            Lista de dicionários com informações dos produtos
        """
        import time
        import random
        
        print(f"📦 Coletando informações de {len(product_urls)} produtos...\n")
        print(f"⏱️  Delay entre requisições: {delay_between_requests}s (com variação aleatória)\n")
        
        collected_products = []
        successful = 0
        failed = 0
        
        for i, url in enumerate(product_urls, 1):
            print(f"[{i}/{len(product_urls)}] Processando: {url[:60]}...")
            
            try:
                product_info = extract_product_details(url)
                
                if product_info.get('success'):
                    collected_products.append(product_info)
                    successful += 1
                    nome = product_info.get('nome', 'Produto sem nome')
                    print(f"    ✓ {nome[:60]}")
                else:
                    failed += 1
                    error = product_info.get('error', 'Erro desconhecido')
                    print(f"    ❌ Erro: {error[:80]}")
                    
            except Exception as e:
                failed += 1
                error_msg = str(e)[:100]
                print(f"    ❌ Erro ao processar: {error_msg}")
                collected_products.append({
                    'url': url,
                    'success': False,
                    'error': error_msg,
                    'nome': 'Erro ao carregar'
                })
            
            # Delay entre requisições (exceto na última)
            if i < len(product_urls):
                # Adicionar variação aleatória ao delay
                actual_delay = delay_between_requests + random.uniform(-0.5, 1.0)
                actual_delay = max(1.0, actual_delay)  # Mínimo de 1 segundo
                time.sleep(actual_delay)
            
            print()
        
        print(f"📊 Resumo: {successful} sucesso, {failed} falhas\n")
        
        self.products = collected_products
        return collected_products
    
    def organize_to_table(self, products: List[Dict] = None) -> pd.DataFrame:
        """
        Organiza os produtos em uma tabela estruturada.
        
        Args:
            products: Lista de produtos (opcional, usa self.products se não fornecido)
            
        Returns:
            DataFrame do pandas com os produtos organizados
        """
        if products is None:
            products = self.products
        
        if not products:
            return pd.DataFrame()
        
        # Preparar dados para a tabela
        table_data = []
        
        for product in products:
            if not product.get('success'):
                continue
            
            row = {
                'Nome do Produto': product.get('nome', 'N/A'),
                'Descrição': product.get('descricao', product.get('descricao_completa', 'N/A')[:200]),
                'Descrição Completa': product.get('descricao_completa', 'N/A')[:500] if product.get('descricao_completa') else 'N/A',
                'Idioma': ', '.join(product.get('idioma', [])) if product.get('idioma') else 'N/A',
                'Preço': product.get('preco', 'N/A'),
                'Preço Original': product.get('preco_original', 'N/A'),
                'Avaliação': product.get('avaliacao', 'N/A'),
                'Nº Avaliações': product.get('num_avaliacoes', 'N/A'),
                'Duração': product.get('duracao', 'N/A'),
                'Cancelamento': product.get('cancelamento', 'N/A'),
                'Inclui': '; '.join(product.get('inclui', [])[:5]) if product.get('inclui') else 'N/A',
                'URL': product.get('url', 'N/A')
            }
            
            # Adicionar detalhes extras
            details = product.get('detalhes', {})
            for key, value in details.items():
                if key not in row:
                    row[key] = value
            
            table_data.append(row)
        
        df = pd.DataFrame(table_data)
        return df
    
    def display_table(self, df: pd.DataFrame = None, max_rows: int = None):
        """
        Exibe a tabela formatada de forma mais legível.
        
        Args:
            df: DataFrame (opcional, cria um novo se não fornecido)
            max_rows: Número máximo de linhas a exibir
        """
        if df is None:
            df = self.organize_to_table()
        
        if df.empty:
            print("⚠️  Nenhum produto para exibir.")
            return
        
        print("=" * 100)
        print("📊 TABELA DE PRODUTOS - TORRE EIFFEL (CIVITATIS)")
        print("=" * 100)
        print()
        
        # Selecionar colunas principais para exibição
        main_columns = ['Nome do Produto', 'Preço', 'Idioma', 'Duração', 'Avaliação', 'Nº Avaliações']
        available_columns = [col for col in main_columns if col in df.columns]
        
        # Criar DataFrame simplificado para exibição
        display_df = df[available_columns].copy()
        
        # Limitar tamanho das colunas de texto
        if 'Nome do Produto' in display_df.columns:
            display_df['Nome do Produto'] = display_df['Nome do Produto'].str[:60]
        
        # Exibir tabela simplificada
        print(display_df.to_string(index=False))
        print()
        
        # Exibir detalhes completos de cada produto
        print("=" * 100)
        print("📋 DETALHES COMPLETOS DOS PRODUTOS")
        print("=" * 100)
        print()
        
        for idx, row in df.iterrows():
            print(f"\n{'='*100}")
            print(f"PRODUTO {idx + 1}: {row.get('Nome do Produto', 'N/A')}")
            print(f"{'='*100}")
            
            if pd.notna(row.get('Descrição')):
                print(f"\n📝 Descrição:")
                desc = str(row.get('Descrição', ''))[:300]
                print(f"   {desc}...")
            
            if pd.notna(row.get('Preço')):
                print(f"\n💰 Preço: {row.get('Preço')}")
            
            if pd.notna(row.get('Idioma')):
                print(f"\n🌐 Idioma: {row.get('Idioma')}")
            
            if pd.notna(row.get('Duração')):
                print(f"\n⏱️  Duração: {row.get('Duração')}")
            
            if pd.notna(row.get('Avaliação')):
                print(f"\n⭐ Avaliação: {row.get('Avaliação')}/10 ({row.get('Nº Avaliações', 'N/A')} avaliações)")
            
            if pd.notna(row.get('Cancelamento')):
                print(f"\n🔄 Cancelamento: {row.get('Cancelamento')}")
            
            if pd.notna(row.get('Inclui')):
                print(f"\n✅ Inclui:")
                inclui = str(row.get('Inclui', ''))
                for item in inclui.split(';')[:5]:
                    if item.strip():
                        print(f"   • {item.strip()}")
            
            if pd.notna(row.get('URL')):
                print(f"\n🔗 URL: {row.get('URL')}")
            
            print()
        
        print("=" * 100)
        print(f"✅ Total de produtos: {len(df)}")
        print("=" * 100)
    
    def export_to_csv(self, filename: str = None, df: pd.DataFrame = None):
        """
        Exporta a tabela para CSV.
        
        Args:
            filename: Nome do arquivo (opcional, usa timestamp se não fornecido)
            df: DataFrame (opcional, cria um novo se não fornecido)
        """
        if df is None:
            df = self.organize_to_table()
        
        if df.empty:
            print("⚠️  Nenhum produto para exportar.")
            return
        
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"produtos_torre_eiffel_{timestamp}.csv"
        
        df.to_csv(filename, index=False, encoding='utf-8-sig')
        print(f"✓ Tabela exportada para: {filename}")
    
    def export_to_excel(self, filename: str = None, df: pd.DataFrame = None):
        """
        Exporta a tabela para Excel.
        
        Args:
            filename: Nome do arquivo (opcional, usa timestamp se não fornecido)
            df: DataFrame (opcional, cria um novo se não fornecido)
        """
        if df is None:
            df = self.organize_to_table()
        
        if df.empty:
            print("⚠️  Nenhum produto para exportar.")
            return
        
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"produtos_torre_eiffel_{timestamp}.xlsx"
        
        df.to_excel(filename, index=False, engine='openpyxl')
        print(f"✓ Tabela exportada para: {filename}")


if __name__ == "__main__":
    # Exemplo de uso
    print("Agente Organizador de Produtos")
    print("Use este agente para coletar e organizar informações de produtos.")

