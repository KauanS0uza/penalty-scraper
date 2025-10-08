from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time, csv

url = "https://www.penalty.com.br/bolas/futebol/campo"

service = Service(
    r"C:\\Users\\IdeaPad Gaming\\Desktop\\Penalty\\drivers\\chromedriver.exe"
)
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(service=service, options=options)
driver.get(url)
time.sleep(5)

prod_count_anterior = 0
tentativas_sem_novos = 0

while True:
    produtos = driver.find_elements(
        By.CSS_SELECTOR, "div.vtex-search-result-3-x-galleryItem"
    )
    qtd_atual = len(produtos)

    if qtd_atual > prod_count_anterior:
        print(f"🔁 {qtd_atual} produtos carregados até agora...")
        prod_count_anterior = qtd_atual
        tentativas_sem_novos = 0
    else:
        tentativas_sem_novos += 1
        if tentativas_sem_novos >= 3:
            print("✅ Todos os produtos carregados!")
            break

    try:
        ultimo = produtos[-1]
        driver.execute_script("arguments[0].scrollIntoView(true);", ultimo)
    except:
        driver.execute_script("window.scrollBy(0, document.body.scrollHeight/2);")

    time.sleep(4)

produtos = driver.find_elements(
    By.CSS_SELECTOR, "div.vtex-search-result-3-x-galleryItem"
)
dados = []

for produto in produtos:
    try:
        nome = produto.find_element(
            By.CSS_SELECTOR, "span.vtex-product-summary-2-x-productBrand"
        ).text.strip()
    except:
        nome = ""

    try:
        preco_de = produto.find_element(
            By.CSS_SELECTOR, "span.vtex-product-price-1-x-listPriceValue"
        ).text.strip()
        preco_de = f"De: {preco_de}" if preco_de else ""
    except:
        preco_de = ""

    try:
        preco_por = produto.find_element(
            By.CSS_SELECTOR, "span.vtex-product-price-1-x-sellingPriceValue"
        ).text.strip()
        preco_por = f"Por: {preco_por}" if preco_por else ""
    except:
        preco_por = ""

    try:
        img_url = produto.find_element(
            By.CSS_SELECTOR, "img.vtex-product-summary-2-x-image"
        ).get_attribute("src")
    except:
        img_url = ""

    try:
        link_url = produto.find_element(
            By.CSS_SELECTOR, "a.vtex-product-summary-2-x-clearLink"
        ).get_attribute("href")
    except:
        link_url = ""

    dados.append(
        (
            nome,
            preco_de,
            preco_por,
            f"\nImagem: {img_url}\nLink: {link_url}\n",
        )
    )

with open("produtos_penalty.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow(["Nome", "Preço DE", "Preço POR", "URLs"])
    writer.writerows(dados)

print(f"\n✅ Produtos finais: {len(dados)} produtos salvos em 'produtos_penalty.csv'")

driver.quit()
