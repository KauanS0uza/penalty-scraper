# Penalty Scraper 🏆

Script em Python (Selenium) para raspar produtos da página **Penalty — Bolas de Futebol de Campo**.  
Ele coleta **nome, preço, imagem e link** de todos os produtos e salva tudo em um arquivo CSV.

---

## ⚙️ Requisitos

- Python 3.8+
- Google Chrome instalado
- ChromeDriver compatível (versão igual ao Chrome)

Baixe o ChromeDriver em:  
👉 https://googlechromelabs.github.io/chrome-for-testing/

---

## 🚀 Como rodar (Windows PowerShell)

```powershell
# 1. Clonar o repositório
git clone https://github.com/KauanS0uza/penalty-scraper.git
cd penalty-scraper

# 2. Criar e ativar ambiente virtual
python -m venv .venv
.\.venv\Scripts\activate

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Rodar o script
python penalty_scraper.py

## 📁 Saída
O script cria o arquivo:
- produtos_penalty.csv

Com colunas:
- Nome | Preço DE | Preço POR | Imagem | Link
```
