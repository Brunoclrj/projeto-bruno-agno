# 🚀 Como Subir o Projeto no GitHub

## 📋 Pré-requisitos

1. Conta no GitHub (crie em https://github.com se não tiver)
2. Git instalado (geralmente já vem no Mac)

## 🔧 Passo a Passo

### 1. Criar Repositório no GitHub

1. Acesse https://github.com
2. Faça login
3. Clique no botão **"+"** no canto superior direito
4. Selecione **"New repository"**
5. Preencha:
   - **Repository name**: `projeto-bruno-agno` (ou o nome que preferir)
   - **Description**: "Agente de Web Scraping especializado na Civitatis.com.br"
   - **Visibility**: Escolha Público ou Privado
   - **NÃO marque** "Initialize with README" (já temos um)
6. Clique em **"Create repository"**

### 2. Conectar o Projeto Local ao GitHub

No Terminal, execute:

```bash
cd ~/projeto_bruno_agno

# Adicionar todos os arquivos
git add .

# Fazer o primeiro commit
git commit -m "Primeiro commit: Agente de Web Scraping Civitatis"

# Conectar ao repositório GitHub (substitua SEU_USUARIO)
git remote add origin https://github.com/SEU_USUARIO/projeto-bruno-agno.git

# Renomear branch para main (se necessário)
git branch -M main

# Enviar para o GitHub
git push -u origin main
```

### 3. Autenticação

Se pedir usuário e senha:
- **Usuário**: Seu usuário do GitHub
- **Senha**: Use um **Personal Access Token** (não sua senha normal)

#### Como criar Personal Access Token:

1. GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token
3. Dê um nome (ex: "projeto-bruno-agno")
4. Selecione escopo: `repo` (marcar tudo)
5. Generate token
6. **COPIE O TOKEN** (você só verá uma vez!)
7. Use o token como senha quando pedir

## ✅ Verificar

Acesse: `https://github.com/SEU_USUARIO/projeto-bruno-agno`

Você deve ver todos os arquivos do projeto!

## 🔄 Atualizar o Projeto no GitHub

Sempre que fizer mudanças:

```bash
cd ~/projeto_bruno_agno
git add .
git commit -m "Descrição das mudanças"
git push
```

## 📝 Comandos Git Úteis

```bash
# Ver status
git status

# Ver histórico
git log

# Ver diferenças
git diff

# Desfazer mudanças não commitadas
git checkout -- arquivo.py
```

## ⚠️ Importante

- **NÃO** commite arquivos CSV gerados (já estão no .gitignore)
- **NÃO** commite a pasta `venv/` (já está no .gitignore)
- **SEMPRE** faça commit antes de fazer push

## 🎯 Resumo Rápido

1. Criar repositório no GitHub
2. `git add .`
3. `git commit -m "Primeiro commit"`
4. `git remote add origin URL_DO_REPOSITORIO`
5. `git push -u origin main`

---

**Dica**: Se tiver problemas, o GitHub mostra os comandos exatos na página do repositório recém-criado!

