# Hava Durumu Sorgulama

Şehir ismi giriyorsun, o şehrin anlık sıcaklık, nem ve rüzgar bilgisini gösteriyor. Python ile yazdım, Open-Meteo API'sini kullanıyor (ücretsiz, üyelik falan gerektirmiyor).

Bunu MIS (Yönetim Bilişim Sistemleri) öğrencisi olarak, TÜBİTAK 2209-A kapsamında yürüttüğüm Hava & Trafik projesine hazırlık amacıyla yazdım. API ile veri çekmeyi ve Python'da temel proje yapısını öğrenmek için küçük bir başlangıç oldu.

## Nasıl çalıştırılır

```
git clone https://github.com/furkanisli/hava_durumu.git
cd hava_durumu
pip install -r requirements.txt
python hava.py
```

Çalıştırınca şehir ismini soruyor, yazıp Enter'a basman yeterli. Çıkmak için q yazabilirsin.

## Örnek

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

## Kullandığım şeyler

- Python 3
- requests kütüphanesi
- Open-Meteo API (geocoding ve forecast kısımları)

## Eklemeyi düşündüklerim

- Haftalık tahmin
- Son aranan şehirleri hatırlama
- Belki ileride basit bir arayüz (Flask ile)

---

Not: Bu proje TÜBİTAK araştırma projemle bağlantılı bir başlangıç niteliğinde, ilerleyen zamanlarda üzerine ekleme yapmayı planlıyorum.
