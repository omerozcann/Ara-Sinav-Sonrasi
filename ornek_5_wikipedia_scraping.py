"""
ORNEK 5 - Herkesce Bilinen Siteden Scraping (Wikipedia)
--------------------------------------------------------
Bu örnek, Wikipedia'dan bir sayfanın başlığını ve ilk paragrafını çeker.
Wikipedia yaygın bilinen bir kaynaktır ve eğitim amaçlı scraping için iyi bir örnektir.

Kurulum:
    pip install requests beautifulsoup4

Çalıştırma:
    python ornek_5_wikipedia_scraping.py

Not:
    Gerçek projelerde robots.txt kurallarını kontrol etmek ve
    istek sıklığını düşük tutmak önemlidir.
"""

from __future__ import annotations

import requests
from bs4 import BeautifulSoup


def scrape_wikipedia_intro(url: str) -> dict[str, str]:
    """
    Verilen Wikipedia URL'sinden:
    - sayfa başlığını
    - içerikteki ilk anlamlı paragrafı
    döndürür.
    """
    headers = {
        # Basit bir User-Agent göndermek çoğu sitede iyi pratiktir.
        "User-Agent": "Mozilla/5.0 (compatible; NLP-Ders-Ornegi/1.0)"
    }
    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Wikipedia'da ana başlık genellikle id="firstHeading" içindedir.
    title_tag = soup.select_one("#firstHeading")
    title = title_tag.get_text(strip=True) if title_tag else "Baslik bulunamadi"

    # İçerik bölgesindeki ilk dolu paragrafı buluyoruz.
    # Çok kısa veya boş metinleri atlıyoruz.
    intro_text = "Paragraf bulunamadi"
    content = soup.select_one("#mw-content-text")
    if content:
        for p in content.select("p"):
            text = p.get_text(" ", strip=True)
            if len(text) > 80:
                intro_text = text
                break

    return {"title": title, "intro": intro_text}


def main() -> None:
    # Örnek olarak "Natural language processing" sayfası seçildi.
    url = "https://en.wikipedia.org/wiki/Natural_language_processing"
    result = scrape_wikipedia_intro(url)

    print(f"Sayfa basligi: {result['title']}\n")
    print("Ilk paragraf:")
    print(result["intro"])


if __name__ == "__main__":
    main()
