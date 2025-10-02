# Scraper OPME Orizon

Sistema de coleta de dados do sistema OPME Orizon via Selenium.

## Estrutura

```
src/
  app/
    selenium_core/
      browser.py          # Gerenciador de navegador
      login.py            # Login automatizado
      navigation.py       # Navegação para área de negociações
      data_extraction.py  # Extração de dados de tabelas
    io/
      save.py             # Salvar JSON/CSV
    cli/
      teste_rapido.py     # Script principal de teste
```

## Instalação

```bash
pip install -r requirements.txt
```

## Configuração

Criar arquivo `.env`:

```
USERNAME=seu_usuario
PASSWORD=sua_senha
HEADLESS=false
```

## Uso

```bash
python -m src.app.cli.teste_rapido
```

O script irá:
1. Fazer login no sistema
2. Navegar para "Negociações por Operadora"
3. Selecionar operadora (Bradesco)
4. Permitir aplicar filtros por Especialidade e Fornecedor
5. Exibir resultados filtrados

## Sistema Alvo

- **URL Base:** `https://opme.orizon.com.br`
- **Autenticação:** Form-based com cookie `.ASPXAUTH`
