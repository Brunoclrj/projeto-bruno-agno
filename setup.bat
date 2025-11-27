@echo off
REM Script de setup para Windows
REM Uso: setup.bat

echo 🚀 Configurando projeto Agente de Web Scraping Civitatis...
echo.

REM Verificar Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python não encontrado. Por favor, instale Python 3.8 ou superior.
    pause
    exit /b 1
)

echo ✓ Python encontrado
echo.

REM Criar ambiente virtual
echo 📦 Criando ambiente virtual...
python -m venv venv

if errorlevel 1 (
    echo ❌ Erro ao criar ambiente virtual
    pause
    exit /b 1
)

echo ✓ Ambiente virtual criado
echo.

REM Ativar ambiente virtual
echo 🔧 Ativando ambiente virtual...
call venv\Scripts\activate.bat

if errorlevel 1 (
    echo ❌ Erro ao ativar ambiente virtual
    pause
    exit /b 1
)

echo ✓ Ambiente virtual ativado
echo.

REM Atualizar pip
echo ⬆️  Atualizando pip...
python -m pip install --upgrade pip --quiet

REM Instalar dependências
echo 📥 Instalando dependências...
pip install -r requirements.txt

if errorlevel 1 (
    echo ❌ Erro ao instalar dependências
    pause
    exit /b 1
)

echo.
echo ✅ Setup concluído com sucesso!
echo.
echo 📝 Próximos passos:
echo    1. Ative o ambiente virtual: venv\Scripts\activate
echo    2. Execute o agente: python test_civitatis_completo.py
echo.
echo 📚 Leia GUIA_USO.md para instruções detalhadas
pause

