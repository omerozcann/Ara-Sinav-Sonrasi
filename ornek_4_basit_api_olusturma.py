"""
ORNEK 4 - Python ile Basit API Olusturma (Flask)
------------------------------------------------
Bu örnek, Python'da çok temel bir REST API'nin nasıl yazıldığını gösterir.

Kurulum:
    pip install flask

Çalıştırma:
    python ornek_4_basit_api_olusturma.py

Test:
    Tarayıcıdan veya Postman ile:
    - http://127.0.0.1:5000/
    - http://127.0.0.1:5000/selam/Omer
"""

from flask import Flask, jsonify


# Flask uygulamasını başlatıyoruz.
app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    """
    Ana endpoint:
    API'nin çalıştığını kontrol etmek için kullanılır.
    """
    return jsonify(
        {
            "mesaj": "Merhaba, API calisiyor.",
            "durum": "ok",
        }
    )


@app.route("/selam/<isim>", methods=["GET"])
def selamla(isim: str):
    """
    Parametreli endpoint:
    URL'den gelen ismi alır ve kişiye özel mesaj döner.
    """
    return jsonify(
        {
            "mesaj": f"Merhaba {isim}, Python API dersine hos geldin!",
        }
    )


if __name__ == "__main__":
    # debug=True: geliştirme sırasında hata detaylarını görmeyi kolaylaştırır.
    # Üretim ortamında debug kapalı olmalıdır.
    app.run(host="127.0.0.1", port=5000, debug=True)
