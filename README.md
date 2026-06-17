# Akilli Sehir IoT Sistemi

Bu proje, Bulut Bilisim dersi icin gelistirilmis bir akilli sehir IoT uygulamasidir. Python ile uretilen sensor verileri MQTT protokolu kullanilarak AWS IoT Core'a gonderilir. AWS Lambda verileri isleyerek MongoDB Atlas'a kaydeder. Flask tabanli dashboard ise verileri tablo ve grafik olarak gosterir.

Video:https://youtu.be/dgGy8dRIF78

site linki: http://98.82.178.113:5000
---

## Sistem Mimarisi

```text
Python Sensor Simulasyonu
↓
AWS IoT Core
↓
AWS IoT Rule
↓
AWS Lambda
↓
MongoDB Atlas
↓
Flask Dashboard
```

Sistem; sicaklik, hava kalitesi, trafik yogunlugu, otopark doluluk orani ve gurultu seviyesi verilerini takip eder. Sensor simulasyonu yaklasik her 3 saniyede bir yeni veri uretir. Dashboard ise verileri 5 saniyede bir yeniler.

---

## Kullanilan Teknolojiler

* **Backend:** Python, Flask
* **IoT ve Mesajlasma:** AWS IoT Core, MQTT
* **Serverless:** AWS Lambda
* **Veritabani:** MongoDB Atlas
* **Frontend:** HTML, CSS, JavaScript, Chart.js

---

## Kurulum ve Calistirma

Proje klasorunde terminal acarak asagidaki komutlari sirayla calistirin:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Dashboard su adresten acilir:

```text
http://127.0.0.1:5000/
```

Daha sonra ikinci bir terminal acin, sanal ortami aktif edin ve sensor simulasyonunu baslatin:

```bash
.venv\Scripts\activate
python sensor_simulator.py
```

Projenin calisabilmesi icin `.env` dosyasinda asagidaki bilgiler bulunmalidir:

```env
MONGO_URI=MongoDB_Atlas_baglanti_adresi
AWS_IOT_ENDPOINT=AWS_IoT_endpoint_adresi
AWS_IOT_TOPIC=smartcity/sensors/data
```

AWS sertifikalari `certs` klasorunde bulunmalidir:

```text
AmazonRootCA1.pem
device.pem.crt
private.pem.key
```

Veriler MongoDB Atlas uzerinde su koleksiyona kaydedilir:

```text
smart_city_db → sensor_data_from_lambda
```

---

## Test

Proje; AWS IoT MQTT Test Client, Lambda Test, CloudWatch Logs ve MongoDB Atlas kullanilarak test edilmistir. Sensor verilerinin AWS IoT Core'a ulastigi, Lambda'nin tetiklendigi ve verilerin MongoDB Atlas'a kaydedildigi dogrulanmistir.

---

## Guvenlik

Asagidaki dosyalar GitHub'a yuklenmemelidir:

```text
.env
.venv/
__pycache__/
certs/
```

---

## Sonuc

Bu proje ile IoT sensorlerinden veri toplama, buluta gonderme, Lambda ile isleme, MongoDB Atlas'a kaydetme ve web dashboard uzerinde gercek zamanli gorsellestirme islemleri gerceklestirilmistir.
