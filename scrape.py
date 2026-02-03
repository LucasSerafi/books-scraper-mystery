import re
import requests
from bs4 import BeautifulSoup
from openpyxl import Workbook

MYSTERY_URL = "https://books.toscrape.com/catalogue/category/books/mystery_3/index.html"
GBP_TO_BRL = 7.00

RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}


def get_page(url):
    """Baixa uma página e retorna o HTML (ou None se der erro)."""
    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        return response.text
    except Exception as e:
        print(f"[ERRO] Não consegui acessar: {url}\nMotivo: {e}")
        return None


def get_price_gbp(text):
    """Extrai o número do preço: '£51.77' -> 51.77"""
    match = re.search(r"(\d+(\.\d+)?)", text or "")
    if not match:
        return None
    return float(match.group(1))


def get_rating(article):
    """Lê o rating pelo class: <p class='star-rating Three'> -> 3"""
    p = article.select_one("p.star-rating")
    if not p:
        return None

    classes = p.get("class", [])
    for c in classes:
        if c in RATING_MAP:
            return RATING_MAP[c]
    return None


def scrape_mystery_books(start_url):
    books = []
    url = start_url

    while url:
        html = get_page(url)
        if not html:
            break

        soup = BeautifulSoup(html, "html.parser")
        items = soup.select("article.product_pod")

        if not items:
            print(f"[AVISO] Nenhum livro encontrado em {url}")

        for item in items:
            a = item.select_one("h3 a")
            title = a.get("title") if a and a.has_attr("title") else "(sem título)"

            price_tag = item.select_one("p.price_color")
            price_gbp = get_price_gbp(price_tag.get_text(strip=True) if price_tag else "")

            availability_tag = item.select_one("p.instock.availability")
            availability = availability_tag.get_text(strip=True) if availability_tag else "(não informado)"

            rating = get_rating(item)
            price_brl = round(price_gbp * GBP_TO_BRL, 2) if price_gbp is not None else None

            books.append({
                "Título": title,
                "Preço_GBP": price_gbp,
                "Disponibilidade": availability,
                "Avaliação": rating,
                "Preço_BRL": price_brl
            })

        next_link = soup.select_one("li.next a")
        if next_link and next_link.has_attr("href"):
            url = requests.compat.urljoin(url, next_link["href"])
        else:
            url = None

    return books


def save_to_excel(books, filename="mystery_books.xlsx"):
    wb = Workbook()
    ws = wb.active
    ws.title = "Mystery"

    headers = ["Título", "Preço_GBP", "Preço_BRL", "Disponibilidade", "Avaliação"]
    ws.append(headers)

    for b in books:
        ws.append([
            b["Título"],
            b["Preço_GBP"],
            b["Preço_BRL"],
            b["Disponibilidade"],
            b["Avaliação"]
        ])

    wb.save(filename)


def main():
    print("Iniciando scraping da categoria Mystery...")
    books = scrape_mystery_books(MYSTERY_URL)
    print(f"Total de livros coletados: {len(books)}")

    if books:
        save_to_excel(books, "mystery_books.xlsx")
        print("Arquivo Excel gerado: mystery_books.xlsx")
    else:
        print("Nenhum dado coletado. Excel não foi gerado.")


if __name__ == "__main__":
    main()

