# SmartLead AI

SmartLead AI, Vegavest Capital için geliştirilmiş yapay zekâ destekli müşteri iletişim ve lead toplama uygulamasıdır.

## Proje Ne Yapıyor?

SmartLead AI, kullanıcıların yapay zekâ asistanıyla iletişim kurmasını ve iletişim bilgilerini bırakarak ekiple iletişime geçmesini sağlar.

Sistem iki temel özelliğe sahiptir:

* Yapay zekâ destekli sohbet
* Lead (müşteri adayı) toplama formu

Kullanıcı ad soyad, telefon ve mesaj bilgilerini gönderdiğinde bilgiler Flask backend üzerinden alınarak veritabanına kaydedilir.

## Kullanılan Teknolojiler

* Python
* Flask
* SQLite
* Gunicorn
* Yapay zekâ API'si
* Wix / Velo
* Render
* GitHub

## Nasıl Çalıştırılır?

Projeyi indirdikten sonra gerekli Python paketleri yüklenir:

```bash
pip install -r requirements.txt
```

Gerekli gizli anahtarlar `.env` dosyasına eklenir.

Uygulama aşağıdaki komutla başlatılabilir:

```bash
gunicorn run:app
```

## Canlı Sistem

Render backend:

https://smartlead-ai-s9ws.onrender.com

Health kontrolü:

https://smartlead-ai-s9ws.onrender.com/health

## Güvenlik

Gizli API anahtarları ve ortam değişkenleri `.env` dosyasında tutulur.

`.env` dosyası güvenlik nedeniyle GitHub deposuna yüklenmez.
