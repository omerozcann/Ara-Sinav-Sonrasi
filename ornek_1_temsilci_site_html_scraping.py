"""
ORNEK 1 - Temel HTML Scraping (requests + BeautifulSoup)
-------------------------------------------------------
Bu örnek, bir web sayfasının HTML içeriğini çekip belirli alanları ayıklamanın
en temel yolunu gösterir.

Hedef site: http://books.toscrape.com/
Bu site eğitim amaçlı scraping alıştırmaları için hazırlanmıştır.

Kazanımlar:
1) HTTP isteği gönderme
2) HTML parse etme
3) CSS selector ile veri çekme
4) Veriyi tablo benzeri biçimde yazdırma

Kurulum:
    pip install requests beautifulsoup4

Çalıştırma:
    python ornek_1_temsilci_site_html_scraping.py
"""

from __future__ import annotations

import requests
from bs4 import BeautifulSoup


def scrape_books_homepage(url: str) -> list[dict[str, str]]:
    """
    Ana sayfadaki kitap kartlarından başlık, fiyat ve stok bilgisini çeker.
    """
    # 1) Sunucuya GET isteği gönderiyoruz.
    # timeout eklemek, ağ beklemelerinde kodun sonsuza kadar asılmasını engeller.
    response = requests.get(url, timeout=15)

    # 2) HTTP hata kodlarını (4xx/5xx) yakalamak için kontrol.
    response.raise_for_status()

    # 3) Gelen HTML metnini BeautifulSoup ile parse ediyoruz.
    soup = BeautifulSoup(response.text, "html.parser")

    # Her kitap kartı article.product_pod etiketinde.
    book_cards = soup.select("article.product_pod")

    books: list[dict[str, str]] = []
    for card in book_cards:
        # Başlık, <h3> içindeki <a> etiketinin title özelliğinde.
        title = card.select_one("h3 a")["title"].strip()

        # Fiyat, .price_color sınıfında.
        price = card.select_one(".price_color").get_text(strip=True)

        # Stok bilgisi, .instock.availability sınıfında.
        availability = card.select_one(".instock.availability").get_text(strip=True)

        books.append(
            {
                "title": title,
                "price": price,
                "availability": availability,
            }
        )

    return books


def main() -> None:
    url = "http://books.toscrape.com/"
    books = scrape_books_homepage(url)

    print(f"\nToplam çekilen kitap sayısı: {len(books)}\n")
    for idx, book in enumerate(books, start=1):
        print(f"{idx:02d}. {book['title']}")
        print(f"    Fiyat: {book['price']}")
        print(f"    Stok:  {book['availability']}\n")

    # Not: Gerçek projelerde veriyi dosyaya (CSV/JSON/DB) yazmak yaygındır.
    # Bu örnek, konunun temel mantığını göstermek için sadece ekrana yazdırır.


if __name__ == "__main__":
    main()
