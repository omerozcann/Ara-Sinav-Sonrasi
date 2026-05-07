"""
ORNEK 2 - Sayfalama (Pagination) ve Detay Veri Toplama
-------------------------------------------------------
Bu örnek, birden fazla sayfayı gezerek (pagination) veri toplamayı gösterir.
Alınan veriler JSON dosyasına kaydedilir.

Hedef site: http://quotes.toscrape.com/
Eğitim amaçlı, scraping'e uygun bir örnek sitedir.

Kazanımlar:
1) Birden fazla sayfayı döngü ile gezme
2) Her öğeden birden fazla alan çekme (quote, author, tags)
3) Hata yönetimi
4) Veriyi JSON dosyasına yazma

Kurulum:
    pip install requests beautifulsoup4

Çalıştırma:
    python ornek_2_sayfalama_ve_detay_scraping.py
"""

from __future__ import annotations

import json
from pathlib import Path

import requests
from bs4 import BeautifulSoup


BASE_URL = "http://quotes.toscrape.com/page/{}/"
OUTPUT_FILE = Path("quotes_verisi.json")


def scrape_quotes(max_page: int = 3) -> list[dict[str, object]]:
    """
    Belirtilen sayfa sayısına kadar alıntıları toplar.
    max_page=3 ise 1, 2 ve 3. sayfalar gezilir.
    """
    all_quotes: list[dict[str, object]] = []

    for page in range(1, max_page + 1):
        url = BASE_URL.format(page)
        print(f"[Bilgi] Sayfa çekiliyor: {url}")

        try:
            response = requests.get(url, timeout=15)
            response.raise_for_status()
        except requests.RequestException as exc:
            # Ağ/HTTP kaynaklı bir hata olursa o sayfayı atlayıp devam ediyoruz.
            print(f"[Uyarı] Sayfa alınamadı ({url}): {exc}")
            continue

        soup = BeautifulSoup(response.text, "html.parser")
        quote_blocks = soup.select("div.quote")

        # Sayfada hiç alıntı yoksa muhtemelen sınırı aştık.
        if not quote_blocks:
            print(f"[Bilgi] Sayfa {page} boş geldi, tarama sonlandırılıyor.")
            break

        for block in quote_blocks:
            text = block.select_one("span.text").get_text(strip=True)
            author = block.select_one("small.author").get_text(strip=True)
            tags = [tag.get_text(strip=True) for tag in block.select("div.tags a.tag")]

            all_quotes.append(
                {
                    "page": page,
                    "text": text,
                    "author": author,
                    "tags": tags,
                }
            )

    return all_quotes


def save_json(data: list[dict[str, object]], output_path: Path) -> None:
    """
    Python listesini JSON dosyasına UTF-8 olarak kaydeder.
    ensure_ascii=False sayesinde Turkce karakterler bozulmadan yazılır.
    """
    with output_path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def main() -> None:
    # Ders anlatımında kolay gözlem için ilk 3 sayfa örnekleniyor.
    quotes = scrape_quotes(max_page=3)
    save_json(quotes, OUTPUT_FILE)

    print(f"\nToplam çekilen alıntı sayısı: {len(quotes)}")
    print(f"Veri dosyası oluşturuldu: {OUTPUT_FILE.resolve()}")

    # Ek öğretim notu:
    # NLP dersinde bu veriler;
    # - yazara göre sınıflandırma,
    # - etiket (tag) bazlı kümeleme,
    # - metin temizleme ve tokenizasyon
    # gibi çalışmalarda kullanılabilir.


if __name__ == "__main__":
    main()
