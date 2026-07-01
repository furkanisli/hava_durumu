"""
Basit Hava Durumu Sorgulama Uygulaması
----------------------------------------
Kullanıcının girdiği şehir adına göre güncel hava durumu bilgisini getirir.
Open-Meteo API kullanılır (ücretsiz, API key gerektirmez).

Kullanım:
    python hava.py
"""

import requests


def sehir_koordinat_bul(sehir_adi):
    """
    Girilen şehir adını enlem/boylam koordinatına çevirir.
    Open-Meteo'nun ücretsiz geocoding servisini kullanır.
    """
    url = "https://geocoding-api.open-meteo.com/v1/search"
    parametreler = {
        "name": sehir_adi,
        "count": 1,          # sadece en iyi eşleşmeyi al
        "language": "tr"
    }

    try:
        cevap = requests.get(url, params=parametreler, timeout=10)
        cevap.raise_for_status()
        veri = cevap.json()
    except requests.exceptions.RequestException:
        print("İnternet bağlantısında bir sorun oluştu, tekrar dene.")
        return None

    # Şehir bulunamadıysa "results" anahtarı hiç gelmez
    if "results" not in veri:
        return None

    ilk_sonuc = veri["results"][0]
    return {
        "isim": ilk_sonuc["name"],
        "ulke": ilk_sonuc.get("country", "Bilinmiyor"),
        "enlem": ilk_sonuc["latitude"],
        "boylam": ilk_sonuc["longitude"]
    }


def hava_durumu_getir(enlem, boylam):
    """
    Verilen koordinat için anlık hava durumu bilgisini döndürür.
    """
    url = "https://api.open-meteo.com/v1/forecast"
    parametreler = {
        "latitude": enlem,
        "longitude": boylam,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
    }

    try:
        cevap = requests.get(url, params=parametreler, timeout=10)
        cevap.raise_for_status()
        veri = cevap.json()
    except requests.exceptions.RequestException:
        print("Hava durumu bilgisi alınamadı, tekrar dene.")
        return None

    return veri["current"]


def hava_durumunu_yazdir(sehir_bilgisi, hava_bilgisi):
    """
    Sonuçları kullanıcının okuyacağı şekilde ekrana basar.
    """
    print("\n" + "=" * 35)
    print(f"  {sehir_bilgisi['isim']}, {sehir_bilgisi['ulke']}")
    print("=" * 35)
    print(f"  Sıcaklık   : {hava_bilgisi['temperature_2m']} °C")
    print(f"  Nem        : {hava_bilgisi['relative_humidity_2m']} %")
    print(f"  Rüzgar Hızı: {hava_bilgisi['wind_speed_10m']} km/s")
    print("=" * 35 + "\n")


def ana_program():
    print("=== Hava Durumu Sorgulama ===")
    print("Çıkmak için 'q' yazabilirsin.\n")

    while True:
        sehir_adi = input("Şehir adı gir: ").strip()

        if sehir_adi.lower() == "q":
            print("Görüşürüz!")
            break

        if sehir_adi == "":
            print("Lütfen bir şehir adı gir.\n")
            continue

        sehir_bilgisi = sehir_koordinat_bul(sehir_adi)

        if sehir_bilgisi is None:
            print(f"'{sehir_adi}' bulunamadı, tekrar dene.\n")
            continue

        hava_bilgisi = hava_durumu_getir(
            sehir_bilgisi["enlem"],
            sehir_bilgisi["boylam"]
        )

        if hava_bilgisi is None:
            continue

        hava_durumunu_yazdir(sehir_bilgisi, hava_bilgisi)


if __name__ == "__main__":
    ana_program()
