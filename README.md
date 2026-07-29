# Anka ZENITH-GM Ground Station

Modern, modüler ve gerçek zamanlı çalışan model uydu yer istasyonu yazılımı.

---

##  Proje Hakkında

Anka ZENITH-GM Ground Station, Teknofest Model Uydu Yarışması kapsamında geliştirilen, uçuş sırasında gelen telemetri verilerini gerçek zamanlı olarak izleyen, analiz eden ve operatöre güvenli karar desteği sağlayan masaüstü yer istasyonu yazılımıdır.

Yazılım Python dili ile geliştirilmiş olup PyQt5 tabanlı modern bir kullanıcı arayüzüne sahiptir.

Sistem;

- Gerçek zamanlı telemetri takibi
- Harita üzerinden görev takibi
- Alarm yönetimi (ARAS)
- Sensör sağlık izleme
- Uydu yönelim (IMU) gösterimi
- Grafik analizi
- Komut merkezi
- Telemetri kayıt sistemi

modüllerinden oluşmaktadır.

---

#  Özellikler

##  Canlı Telemetri

Gerçek zamanlı olarak;

- Batarya
- Sinyal Gücü
- İşlemci Kullanımı
- RAM Kullanımı
- İrtifa
- Hız
- Düşey Hız
- Sıcaklık

verileri görüntülenmektedir.

---

##  Canlı Harita

Harita modülü;

- Uydu konumunu canlı takip eder.
- Kamerayı uydu üzerinde tutar.
- Uydu hareket ettikçe haritayı otomatik kaydırır.
- Geçilen rotayı mavi iz olarak çizer.
- Anlık koordinat bilgilerini gösterir.

---

##  Uydu Yönelim Göstergesi

Gerçek zamanlı olarak;

- Roll
- Pitch
- Yaw

değerleri okunur.

IMU paneli sayesinde operatör uydunun uzaydaki yönelimini grafiksel olarak takip edebilir.

---

##  Grafik Sistemi

Sistem;

- Canlı sıcaklık
- Batarya
- Haberleşme
- İşlemci kullanımı
- Bellek kullanımı

gibi verileri grafik halinde göstermektedir.

---

# ⚠ ARAS (Arayüz Alarm Sistemi)

ARAS, uçuş sırasında oluşabilecek kritik durumların operatöre gerçek zamanlı olarak bildirilmesi amacıyla geliştirilmiştir.

İzlenen parametreler:

- Batarya
- Sıcaklık
- Haberleşme
- Düşey Hız
- GPS Sağlığı
- MPU Sağlığı
- Basınç Sensörü
- Batarya Modülü
- Haberleşme Modülü
- APAM Durumu

---

##  Watchdog Sistemi

ARAS içerisinde bağımsız çalışan bir Watchdog mekanizması bulunmaktadır.

Watchdog;

- Telemetri paket akışını
- Veri gecikmesini
- Veri kesintisini

sürekli olarak denetler.

Belirlenen süre boyunca veri alınamazsa operatöre alarm üretir.

---

##  Alarm Doğrulama Sistemi

Yanlış alarm oluşmasını engellemek amacıyla sistem tek bir veri paketi ile alarm üretmez.

Alarm üretilebilmesi için;

- aynı anomalinin
- belirli sayıda
- ardışık telemetri paketinde

devam etmesi gerekir.

---

##  Alarm Türleri

ARAS üç alarm seviyesine sahiptir.

- 🟢 Normal
- 🟠 Warning
- 🔴 Critical

Kritik durumlarda;

- Popup
- Sesli uyarı
- Alarm kaydı

oluşturulmaktadır.

---

#  Devre Elemanı Sağlık Takibi

Sistem aşağıdaki donanımların sağlık durumunu izlemektedir.

- GPS
- MPU
- Basınç Sensörü
- Haberleşme Modülü
- Batarya Modülü

Her donanım;

- Sağlık yüzdesi
- Durumu
- Arıza nedeni

ile birlikte görüntülenmektedir.

Operatör isterse cihazları manuel olarak devre dışı bırakabilir veya tekrar aktif hale getirebilir.

---

#  Veri Kayıt Sistemi

Yazılım;

- Telemetri kayıtlarını
- Alarm kayıtlarını
- Görev loglarını

CSV formatında otomatik olarak saklayabilmektedir.

---

#  Komut Merkezi

Komut Merkezi üzerinden;

- Görev komutları
- Sistem komutları
- Acil durum işlemleri

yer istasyonundan uyduya gönderilebilmektedir.

---

#  APAM Takibi

Yer istasyonu yazılımı APAM durumunu gerçek zamanlı olarak takip etmektedir.

APAM aktivasyonu gerçekleştiğinde;

- Alarm oluşturulur.
- Operatöre bildirilir.
- Alarm geçmişine kaydedilir.

---

# ⚙ Sistem Modülü

Sistem modülü;

- Genel sistem durumu
- Bellek kullanımı
- İşlemci yükü
- Çalışan servisler

gibi bilgileri operatöre sunmaktadır.

---

# 🎨 Tema Desteği

Desteklenen temalar;

- 🌙 Dark Theme
- ☀ Light Theme

---

#  Kullanılan Teknolojiler

- Python
- PyQt5
- PyQtGraph
- CSV
- Datetime
- Time
- QTimer
- QPainter
- QMessageBox
- Signals / Slots

---

#  Proje Yapısı

```
Anka_ZENITH-GM_GROUND_STATION

│
├── assets
├── config
├── core
│   ├── alarm.py
│   ├── communication.py
│   ├── database.py
│   ├── simulator.py
│   └── telemetry.py
│
├── data
│
├── resources
│   ├── themes
│   ├── dark.css
│   ├── light.css
│   └── style.css
│
├── ui
│   ├── dashboard.py
│   ├── telemetry_page.py
│   ├── map_page.py
│   ├── graphs_page.py
│   ├── command_page.py
│   ├── alarm_page.py
│   ├── logs_page.py
│   ├── system_page.py
│   ├── settings_page.py
│   └── main_window.py
│
├── widgets
│   ├── cards.py
│   ├── charts.py
│   ├── indicators.py
│   ├── map_widget.py
│   ├── orientation_widget.py
│   ├── panels.py
│   ├── sidebar.py
│   ├── status_panel.py
│   └── telemetry_box.py
│
├── main.py
└── requirements.txt
```

---

# ▶ Kurulum

```bash
git clone https://github.com/ipekoztekin/yer-istasyonu-yazilimi.git

cd yer-istasyonu-yazilimi

pip install -r requirements.txt

python main.py
```

---

#  Arayüz

Yer istasyonu yazılımı aşağıdaki temel modüllerden oluşmaktadır.

- Dashboard
- Telemetri
- Harita
- Grafikler
- Komut Merkezi
- ARAS
- Veri Kayıtları
- Sistem
- Ayarlar

---

# 👨‍💻 Geliştirici

**İpek Öztekin**

Teknofest Model Uydu Yarışması

Anka ZENITH-GM Ground Station Project