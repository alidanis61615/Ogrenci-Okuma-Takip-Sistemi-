# OkuTrack — Manuel Test Senaryoları

Kontrolleri örnek kayıtlarla gerçekleştirin. JSON geri yükleme ve örnek veri yükleme mevcut kayıtları değiştirir.

| Senaryo | Beklenen sonuç |
| --- | --- |
| Öğrenci ekleme | Öğrenci listesi ve toplam öğrenci sayısı güncellenir |
| Kitap ekleme | Kitap listesi ve toplam kitap sayısı güncellenir |
| Okuma kaydı | Sayfa/dakika toplamları, günlük hedef ve grafik güncellenir |
| Öğrenci filtresi | Yalnızca seçili öğrencinin okuma geçmişi gösterilir |
| Öğrenci sıralaması | Toplam sayfaya göre azalan sıralama görünür |
| Öğrenci analizi | Sayfa, dakika, farklı kitap ve okuma günü doğru hesaplanır |
| Sayfayı yenileme | Kaydedilen veriler korunur |
| CSV dışa aktarma | Dosya indirilir; Excel'de Türkçe karakterler doğru görünür |
| JSON yedek/geri yükleme | Alınan yedek geri yüklendiğinde kayıtlar geri gelir |
| Örnek veri yükleme | Önce onay istenir; üç öğrenci, üç kitap ve yedi günlük kayıt oluşur |
| Mobil görünüm | Formlar, menüler ve göstergeler küçük ekranda kullanılabilir |

## Otomatik kontrolün kapsamı

GitHub Actions içindeki `ci.yml`, `core.js` ve `app.js` sözdizimini denetler; `npm test` ile Node/jsdom davranış testlerini çalıştırır. Veri doğrulama, ilişkili kayıtların silinmesi, öğrenci analizi, CSV koruması, form işlemleri, yeniden yükleme, bozuk yedek ve depolama hataları kapsanır. jsdom bir gerçek tarayıcı değildir; mobil düzen, gerçek dosya indirme ve cihaz üzerinde kullanım yukarıdaki manuel senaryolarla ayrıca kontrol edilir.

```bash
npm ci --ignore-scripts
npm run check
npm test
```

## Önceki kullanıcı doğrulaması

12 Ekim 2026 tarihinde öğrenci/kitap ekleme, okuma kaydı, grafik ve hedef güncellemesi, veri kalıcılığı, demo yükleme, öğrenci analizi, CSV, JSON yedekleme/geri yükleme ve canlı demo erişimi kullanıcı tarafından çalışır olarak bildirildi.


## OkuTrack 1.3 ek kontroller

- 360 px genişlikte navigasyon, form alanları, filtreler ve okuma kaydı butonlarının yatay taşmadığını kontrol edin.
- Klavye ile gezinin ve odak göstergesinin görünür olduğunu doğrulayın.
- Ekran okuyucuda günlük hedef ilerleme çubuğu ve son yedi günün sütun açıklamalarını kontrol edin.
- Başlangıç tarihi bitiş tarihinden sonra olduğunda uyarı göründüğünü, filtreyi temizleyince kaybolduğunu doğrulayın.
- Mevcut localStorage kayıtlarını ve JSON yedekleri değiştirmeden önce dışa aktarın; güncellemeden sonra aynı verilerle çalıştığını doğrulayın.
- Gerçek ekran görüntülerini yalnızca canlı GitHub Pages üzerinde gerçek tarayıcı testi yapıldıktan sonra, test edilen commit ve tarih bilgisiyle yayımlayın.

Bu depo bir **web uygulamasıdır**, Android APK'sı üretmez. jsdom otomasyonu gerçek mobil tarayıcı veya ekran görüntüsü doğrulamasının yerini tutmaz.
