#!/bin/bash

# Script de setup para facilitar instalação
# Uso: bash setup.sh

echo "🚀 Configurando projeto Agente de Web Scraping Civitatis..."
echo ""

# Verificar Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 não encontrado. Por favor, instale Python 3.8 ou superior."
    exit 1
fi

echo "✓ Python encontrado: $(python3 --version)"
echo ""

# Criar ambiente virtual
echo "📦 Criando ambiente virtual..."
python3 -m venv venv

if [ $? -ne 0 ]; then
    echo "❌ Erro ao criar ambiente virtual"
    exit 1
fi

echo "✓ Ambiente virtual criado"
echo ""

# Ativar ambiente virtual
echo "🔧 Ativando ambiente virtual..."
source venv/bin/activate

if [ $? -ne 0 ]; then
    echo "❌ Erro ao ativar ambiente virtual"
    exit 1
fi

echo "✓ Ambiente virtual ativado"
echo ""

# Atualizar pip
echo "⬆️  Atualizando pip..."
pip install --upgrade pip --quiet

# Instalar dependências
echo "📥 Instalando dependências..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Erro ao instalar dependências"
    exit 1
fi

echo ""
echo "✅ Setup concluído com sucesso!"
echo ""
echo "📝 Próximos passos:"
echo "   1. Ative o ambiente virtual: source venv/bin/activate"
echo "   2. Execute o agente: python test_civitatis_completo.py"
echo ""
echo "📚 Leia GUIA_USO.md para instruções detalhadas"

