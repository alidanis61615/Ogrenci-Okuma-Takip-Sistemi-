# OkuTrack — Öğrenci Okuma Takip Sistemi

Öğrencilerin kitap okuma alışkanlıklarını takip etmek, okuma hedefleri belirlemek ve performanslarını analiz etmek için geliştirilmiş responsive web uygulaması.

**[Canlı uygulama](https://alidanis61615.github.io/Ogrenci-Okuma-Takip-Sistemi-/) · [Sürümler](https://github.com/alidanis61615/Ogrenci-Okuma-Takip-Sistemi-/releases) · [Geliştirici](https://github.com/alidanis61615)**

[![Code quality](https://github.com/alidanis61615/Ogrenci-Okuma-Takip-Sistemi-/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/alidanis61615/Ogrenci-Okuma-Takip-Sistemi-/actions/workflows/ci.yml)
[![Web portfolio](https://github.com/alidanis61615/Ogrenci-Okuma-Takip-Sistemi-/actions/workflows/web-portfolio.yml/badge.svg?branch=main)](https://github.com/alidanis61615/Ogrenci-Okuma-Takip-Sistemi-/actions/workflows/web-portfolio.yml)

## v1.3.0 — Yenilikler

- Yeniden düzenlenen mobil uyumlu okuma paneli, özet kartları ve hedef alanı.
- Son 7 veya 30 güne ait okuma grafiği, dönem toplamı ve öğrenci sıralaması.
- Öğrenci ve kitap bilgilerini mevcut okuma ilişkilerini koruyarak düzenleme.
- Tarih, öğrenci, kitap ve metin filtreleri; son 7 gün kısayolu ve filtreli istatistikler.
- Erişilebilir hedef çubuğu, okuma kaydı düzenleme, CSV ve yazdırılabilir raporlar.
- Önceki JSON yedekleriyle uyumluluk.

<!-- gallery:start -->
## Gerçek uygulama ekran görüntüleri · v1.3.0

Aşağıdaki görseller, kurgusal demo kayıtlarıyla çalışan uygulamanın Chromium tarayıcısındaki gerçek ekran görüntüleridir. [Doğrulama belgesi](docs/media/v1.3.0/verification.json) · [Tarayıcı testleri](https://github.com/alidanis61615/Ogrenci-Okuma-Takip-Sistemi-/actions/runs/50652106981)

### Masaüstü paneli

![OkuTrack masaüstü paneli](docs/media/v1.3.0/dashboard.jpg)

### Okuma geçmişi ve öğrenci analizi

![Filtreli okuma geçmişi](docs/media/v1.3.0/records.jpg)
![Öğrenci analizi](docs/media/v1.3.0/student-analysis.jpg)

### Mobil görünüm

<p align="center">
  <img src="docs/media/v1.3.0/mobile-dashboard.jpg" alt="Mobil okuma paneli" width="300">
  <img src="docs/media/v1.3.0/mobile-goal.jpg" alt="Mobil grafik ve günlük hedef" width="300">
</p>


<!-- gallery:end -->

## Özellikler

| Modül | İşlevler |
| --- | --- |
| Öğrenciler | Ekleme, düzenleme, silme ve bireysel analiz |
| Kitaplar | Kitap ve yazar kaydı, düzenleme, silme |
| Okuma takibi | Tarih, sayfa, dakika, düzenleme ve filtreler |
| Analiz | 7/30 günlük grafik, hedef, sıralama, öğrenci özeti |
| Raporlama | CSV, filtreli CSV, tarayıcı üzerinden PDF |
| Veri güvenliği | Doğrulanan JSON yedekleri ve kurtarma indirmesi |

## Deneyin

1. [Canlı uygulamayı](https://alidanis61615.github.io/Ogrenci-Okuma-Takip-Sistemi-/) açın.
2. **Örnek verileri yükle** düğmesiyle kurgusal demo kayıtlarını oluşturun (mevcut verilerin değiştirilmesi için onay istenir).
3. Grafik dönemini değiştirin, kayıtları filtreleyin ve öğrenci analizini inceleyin.

## Teknolojiler

HTML5 · CSS3 · Vanilla JavaScript · localStorage · Node.js / jsdom · Playwright / Chromium · GitHub Actions · GitHub Pages

## Yerelde çalışma

```bash
git clone https://github.com/alidanis61615/Ogrenci-Okuma-Takip-Sistemi-.git
cd Ogrenci-Okuma-Takip-Sistemi-
python -m http.server 8080
```

Tarayıcıdan http://localhost:8080 adresini açın.

## Testler ve kalite

```bash
npm ci --ignore-scripts
npm run check
npm test
```

[Manuel test senaryoları](TESTING.md) · [Otomatik kontroller](https://github.com/alidanis61615/Ogrenci-Okuma-Takip-Sistemi-/actions)

Tarayıcı testi, gerçek Chromium üzerinde demo, öğrenci/kitap düzenleme, okuma kaydı, tarih filtresi, veri kalıcılığı, CSV/JSON indirme ve mobil taşma kontrollerini çalıştırır. Ekran görüntüleri yalnızca bu kontroller başarılı olduğunda yayınlanır.

## Veri ve kapsam

Uygulama yerel tarayıcı depolaması kullanır, sunucuya kayıt göndermez. Hesap, eşitleme ve çok kullanıcılı yetkilendirme bulunmaz. Tarayıcı verilerini silmeden veya cihaz değiştirmeden önce JSON yedeği alın. Bu proje web uygulamasıdır, native Android APK değildir.

## English overview

OkuTrack is a responsive reading tracker for managing students, books, reading sessions, daily goals and performance analytics. It provides local persistence, validated JSON backups, CSV reporting, and automated browser verification.

**Geliştirici:** [Ali Danış](https://github.com/alidanis61615) · [LinkedIn](https://www.linkedin.com/in/alidanis61615/) · [MIT Lisansı](LICENSE)
