# 📖 Guia Completo de Uso - Passo a Passo

Este guia é para pessoas que não têm experiência com programação. Vamos explicar tudo do zero!

## 🎯 O que você vai fazer?

Você vai usar um programa (agente) que:
1. Acessa o site da Civitatis.com.br
2. Busca produtos (ex: Torre Eiffel)
3. Extrai informações (nome, preço, descrição, etc.)
4. Salva tudo em uma tabela (arquivo CSV)

## 📍 Passo 1: Abrir o Terminal

O Terminal é uma janela onde você digita comandos para o computador.

### No Mac:
1. Pressione `Cmd + Espaço` (Command + Barra de Espaço)
2. Digite: `Terminal`
3. Pressione Enter

### No Windows:
1. Pressione `Win + R`
2. Digite: `cmd`
3. Pressione Enter

**Você verá uma janela preta com texto. Isso é normal!**

## 📍 Passo 2: Encontrar o Projeto

Você precisa "entrar" na pasta do projeto. Digite:

```bash
cd ~/projeto_bruno_agno
```

**O que isso faz?** `cd` significa "change directory" (mudar de pasta). Você está entrando na pasta do projeto.

**Pressione Enter após digitar o comando.**

## 📍 Passo 3: Verificar se está no lugar certo

Digite:

```bash
ls
```

**No Windows, use:**
```bash
dir
```

**O que você deve ver?**
- Arquivos como `main.py`, `test_civitatis_completo.py`, `requirements.txt`
- Uma pasta chamada `venv`
- Uma pasta chamada `tools`

Se você vê isso, está no lugar certo! ✅

## 📍 Passo 4: Ativar o Ambiente Virtual

O ambiente virtual é como uma "caixa" isolada com todas as ferramentas necessárias.

Digite:

```bash
source venv/bin/activate
```

**No Windows, use:**
```bash
venv\Scripts\activate
```

**O que acontece?**
- Você verá `(venv)` aparecer no início da linha
- Isso significa que o ambiente está ativo ✅

**Exemplo do que você verá:**
```
(venv) brunoclrj@MacBook projeto_bruno_agno %
```

## 📍 Passo 5: Executar o Agente

Agora vamos rodar o programa principal!

Digite:

```bash
python test_civitatis_completo.py
```

**O que acontece?**
1. O programa começa a rodar
2. Você verá mensagens na tela mostrando o progresso
3. Ele vai buscar produtos da Torre Eiffel na Civitatis
4. Pode demorar alguns minutos (é normal!)

**Exemplo do que você verá:**
```
================================================================================
🚀 AGENTE DE WEB SCRAPING - PRODUTOS TORRE EIFFEL (CIVITATIS)
================================================================================

🔍 FASE 1: Buscando produtos da Torre Eiffel na Civitatis
✓ Encontradas 8 URLs de produtos...

📦 FASE 2: Coletando informações detalhadas dos produtos
[1/8] Processando: https://www.civitatis.com/pt/paris/...
    ✓ Ingresso do 3º andar da Torre Eiffel
...
```

## 📍 Passo 6: Aguardar a Conclusão

O programa vai:
- Buscar produtos (pode demorar 2-5 minutos)
- Extrair informações
- Criar uma tabela
- Salvar em um arquivo CSV

**No final, você verá:**
```
✅ Processo concluído com sucesso!
💡 Os dados foram salvos em um arquivo CSV.
```

## 📍 Passo 7: Encontrar o Arquivo Gerado

O arquivo CSV foi salvo na mesma pasta do projeto.

**Para ver os arquivos CSV gerados, digite:**
```bash
ls *.csv
```

**No Windows:**
```bash
dir *.csv
```

**Você verá algo como:**
```
produtos_torre_eiffel_20251126_202045.csv
```

## 📍 Passo 8: Abrir o Arquivo CSV

### Opção 1: Excel (Windows/Mac)
1. Abra o Excel
2. Arquivo → Abrir
3. Navegue até a pasta `projeto_bruno_agno`
4. Selecione o arquivo `.csv`
5. Clique em Abrir

### Opção 2: Google Sheets (Online)
1. Acesse https://sheets.google.com
2. Clique em "Arquivo" → "Importar"
3. Selecione "Fazer upload"
4. Escolha o arquivo CSV
5. Clique em "Importar dados"

## 🎓 Comandos Úteis (Para Referência)

### Ver onde você está:
```bash
pwd
```

### Ver arquivos na pasta:
```bash
ls          # Mac/Linux
dir         # Windows
```

### Entrar em uma pasta:
```bash
cd nome_da_pasta
```

### Voltar uma pasta:
```bash
cd ..
```

### Sair do ambiente virtual:
```bash
deactivate
```

### Ver ajuda de um comando:
```bash
python test_civitatis_completo.py --help
```

## ❓ Problemas Comuns

### "Comando não encontrado"
- Verifique se digitou corretamente
- Certifique-se de estar na pasta certa (`cd ~/projeto_bruno_agno`)

### "Python não encontrado"
- No Mac, tente: `python3` em vez de `python`
- Verifique se Python está instalado: `python --version`

### "Ambiente virtual não encontrado"
- Certifique-se de estar na pasta do projeto
- Verifique se a pasta `venv` existe

### "Erro 406" ou "Bloqueado"
- O site pode estar bloqueando. Isso é normal.
- Tente novamente mais tarde
- Alguns produtos podem não ser coletados

### "Muito lento"
- É normal! O programa é lento de propósito para evitar bloqueios
- Pode levar 5-10 minutos para coletar todos os produtos

## 🎯 Resumo Rápido

1. Abrir Terminal
2. `cd ~/projeto_bruno_agno`
3. `source venv/bin/activate` (ou `venv\Scripts\activate` no Windows)
4. `python test_civitatis_completo.py`
5. Aguardar conclusão
6. Abrir o arquivo CSV gerado

## 💡 Dicas

- **Sempre ative o ambiente virtual** antes de rodar o programa
- **Não feche o Terminal** enquanto o programa está rodando
- **Seja paciente** - o processo é intencionalmente lento
- **Salve os arquivos CSV** em um lugar seguro se quiser guardá-los

## 🆘 Precisa de Ajuda?

Se algo não funcionar:
1. Verifique se seguiu todos os passos
2. Leia as mensagens de erro (elas geralmente dizem o que está errado)
3. Certifique-se de estar na pasta correta
4. Verifique se o ambiente virtual está ativo (deve ver `(venv)`)

