"""
ORNEK 3 - API/JSON Uzerinden Veri Cekme ve NLP Icin On Isleme
--------------------------------------------------------------
Web scraping her zaman HTML parse etmek demek değildir.
Bazi siteler veriyi JSON API ile sunar; bu durumda scraping daha temiz olur.

Bu örnek JSONPlaceholder API'sini kullanır:
https://jsonplaceholder.typicode.com/posts

Kazanımlar:
1) JSON endpoint'ten veri alma
2) Basit metin temizleme (normalizasyon)
3) Token frekansı çıkarma (NLP başlangıcı)
4) Sonucu CSV dosyasına yazma

Kurulum:
    pip install requests pandas

Çalıştırma:
    python ornek_3_api_json_scraping_ve_on_isleme.py
"""

from __future__ import annotations

import re
from collections import Counter

import pandas as pd
import requests


API_URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_posts(url: str) -> list[dict]:
    """
    API'den gönderileri (post) JSON formatında alır.
    """
    response = requests.get(url, timeout=15)
    response.raise_for_status()
    return response.json()


def normalize_text(text: str) -> str:
    """
    Metni küçük harfe çevirir, noktalama/sayısal karakterleri temizler,
    birden fazla boşluğu tek boşluğa indirir.
    """
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def most_common_words(texts: list[str], top_n: int = 15) -> list[tuple[str, int]]:
    """
    Tüm metinleri birleştirip en sık geçen kelimeleri döndürür.
    """
    all_tokens: list[str] = []
    for txt in texts:
        all_tokens.extend(txt.split())

    counter = Counter(all_tokens)
    return counter.most_common(top_n)


def main() -> None:
    posts = fetch_posts(API_URL)
    df = pd.DataFrame(posts)

    # body alanını NLP için normalize ediyoruz.
    df["clean_body"] = df["body"].apply(normalize_text)

    # Temizlenmiş metinlerden en sık geçen kelimeleri buluyoruz.
    top_words = most_common_words(df["clean_body"].tolist(), top_n=15)

    # CSV olarak kaydetme: öğretimde veri analizi adımına geçiş kolaylaşır.
    output_file = "posts_temizlenmis.csv"
    df.to_csv(output_file, index=False, encoding="utf-8")

    print(f"Toplam post sayısı: {len(df)}")
    print(f"CSV dosyası oluşturuldu: {output_file}\n")
    print("En sık geçen 15 kelime:")
    for word, freq in top_words:
        print(f"- {word}: {freq}")

    # Ders notu:
    # Bu akış, "veri toplama -> temizleme -> basit istatistiksel analiz"
    # zincirini tek dosyada gösterdiği için NLP giriş derslerinde çok faydalıdır.


if __name__ == "__main__":
    main()
