# Hava Durumu Sorgulama

Terminalden çalışan basit bir Python uygulaması. Girilen şehir adına göre
[Open-Meteo](https://open-meteo.com/) API'sinden güncel sıcaklık, nem ve
rüzgar hızı bilgisini getirir. API key gerektirmez.

## Neden bu proje?

TÜBİTAK 2209-A kapsamında yürüttüğüm Hava & Trafik Web Uygulaması
projesinin ilk küçük adımı olarak, hava durumu verisini bir API'den nasıl
çekip işleyeceğimi öğrenmek için yazdım.

## Kurulum

```bash
git clone https://github.com/KULLANICI_ADIN/hava-durumu.git
cd hava-durumu
pip install -r requirements.txt
```

## Kullanım

```bash
python hava.py
```

Örnek çıktı:

```
Şehir adı gir: Istanbul

===================================
  Istanbul, Türkiye
===================================
  Sıcaklık   : 27.4 °C
  Nem        : 55 %
  Rüzgar Hızı: 12.3 km/s
===================================
```

Çıkmak için `q` yazman yeterli.

## Kullanılan Teknolojiler

- Python 3
- [requests](https://pypi.org/project/requests/) kütüphanesi
- [Open-Meteo API](https://open-meteo.com/) (geocoding + forecast)

## Geliştirme Fikirleri

- 5 günlük tahmin ekleme
- Şehir geçmişini kaydetme
- Basit bir web arayüzü (Flask) ekleme
