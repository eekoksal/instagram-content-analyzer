# Instagram Content Analyzer 📊

Instagram hesabınızdaki içeriklerin detaylı analizini yapan Python uygulaması. Engagement metriklerinden, hashtag analizine, içerik kancaları analizi ve trend analizine kadar tüm verilerinizi analiz edin.

## ✨ Özellikler

### 📈 Analiz Türleri

- **Profil Analizi**: Takipçi sayısı, takip listesi, profil bilgileri
- **İçerik Genel Bakış**: Toplam post, like, yorum sayıları
- **Engagement Metrikleri**: Ortalama engagement, en yüksek/düşük engagement
- **İçerik Türleri**: Fotoğraf vs Video dağılımı ve performansı
- **Hashtag Analizi**: 
  - Kullanılan hashtag'ler ve sıklığı
  - En popüler hashtag'ler
  - Hashtag başına ortalama engagement
- **Yazı Analizi**: 
  - Ortalama yazı uzunluğu
  - Emoji kullanımı
  - Sık kullanılan kelimeler
- **İçerik Kancaları**: 
  - Yazıların ilk satırları analizi
  - En etkili açılış cümlelerinin belirlenmesi
  - Kancanın başarı oranı
- **Paylaşım Zamanlaması**: 
  - En aktif saatler
  - En aktif günler
  - Günlük ortalama post sayısı
- **En İyi Performans Gösteren İçerik**: Top 5 post
- **Trend Analizi**: Zamanla engagement'ın değişimi

### 📋 Çıktı Formatları

- **Excel (.xlsx)**: Çoklu sheet'lerle detaylı veriler
- **PDF**: Rapor formatında sunuş
- **CSV**: Ham veri tabloları
- **JSON**: Tüm analiz verisi ham halinde

## 🚀 Kurulum

### Gereksinimler

- Python 3.8+
- pip (Python paket yöneticisi)

### Adımlar

1. **Repository'i klonlayın**

```bash
git clone https://github.com/eekoksal/instagram-content-analyzer.git
cd instagram-content-analyzer
```

2. **Virtual Environment oluşturun** (Önerilir)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

3. **Gerekli kütüphaneleri yükleyin**

```bash
pip install -r requirements.txt
```

4. **Ortam değişkenlerini ayarlayın**

```bash
# .env.example'ı .env olarak kopyalayın
cp .env.example .env
```

5. **.env dosyasını düzenleyin**

```env
INSTAGRAM_ACCESS_TOKEN=your_access_token_here
INSTAGRAM_BUSINESS_ACCOUNT_ID=your_business_account_id_here
```

## 🔐 Instagram Graph API Kurulumu

### 1. Facebook Developer Hesabı Oluşturma

- https://developers.facebook.com adresine gidin
- "Get Started" butonuna tıklayın
- Giriş yapın veya kaydolun

### 2. App Oluşturma

- Developer Dashboard → "My Apps" → "Create App"
- **App Type**: "Consumer" seçin
- App adı ve ayrıntılarını doldurun

### 3. Instagram Graph API Ekleme

- App Dashboard → "Add Product"
- "Instagram Graph API" → "Set Up"

### 4. Test User Oluşturma

- **Settings** → **Roles** → **Test Users**
- Test user ekleyin
- Instagram hesabına izin verin

### 5. Access Token Oluşturma

- **Tools** → **Graph Explorer**
- "Get Access Token" tıklayın
- Gerekli izinleri seçin:
  - instagram_business_basic
  - instagram_business_content_publishing
  - pages_read_engagement
  - pages_read_user_content
- Token'ı `.env` dosyasına yapıştırın

### 6. Business Account ID Bulma

```bash
# Graph Explorer'da aşağıdaki sorguyu çalıştırın:
# GET /me?fields=id,username
```

Dönen ID'yi `.env` dosyasına yazın.

## 📖 Kullanım

### Temel Kullanım

```bash
python main.py
```

Program:
1. Instagram API'ye bağlanır
2. Profilinizin ve içeriklerinizin verilerini çeker
3. Detaylı analiz yapar
4. Çıktı formatını seçmenizi ister
5. Raporları `output/` klasörüne kaydeder

### Örnek Çıktı

```
==================================================
Instagram Content Analyzer Started
==================================================
✓ Credentials configured
Initializing Instagram API client...
✓ Connected as: @eekoksal
Processing Instagram content data...
✓ Data processing completed

==================================================
ANALYSIS SUMMARY
==================================================
Total Posts: 45
Total Likes: 12,350
Total Comments: 890
Avg Engagement: 289.78

==================================================
GENERATING REPORTS
==================================================
Choose output format(s):
1. JSON
2. Excel
3. CSV
4. PDF
5. All

Enter your choice (1-5): 5
✓ JSON report: output/instagram_analysis_20240131_143022.json
✓ Excel report: output/instagram_analysis_20240131_143022.xlsx
✓ CSV reports generated: 6 files
✓ PDF report: output/instagram_analysis_20240131_143022.pdf

==================================================
✓ Analysis completed successfully!
✓ Reports saved to: output/ directory
==================================================
```

## 📁 Proje Yapısı

```
instagram-content-analyzer/
├── main.py                 # Ana uygulama dosyası
├── instagram_api.py        # Instagram API entegrasyonu
├── data_processor.py       # Veri işleme ve analiz
├── report_generator.py     # Rapor oluşturma
├── config.py               # Konfigürasyon
├── requirements.txt        # Bağımlılıklar
├── .env.example            # Ortam değişkenleri şablonu
├── .gitignore              # Git ignore kuralları
├── README.md               # Bu dosya
├── data/                   # (Otomatik oluşturulur) Ham veri
├── output/                 # (Otomatik oluşturulur) Raporlar
└── logs/                   # (Otomatik oluşturulur) Log dosyaları
```

## 🛠️ Teknik Detaylar

### Kullanılan Kütüphaneler

- **requests**: HTTP istekleri için
- **pandas**: Veri işleme ve analiz
- **openpyxl**: Excel dosya oluşturma
- **reportlab**: PDF oluşturma
- **python-dotenv**: Ortam değişkenleri
- **matplotlib/seaborn**: Grafik (ileride)
- **nltk/textblob**: Duygu analizi (ileride)

### API Limitler

- **Ücretsiz Plan**: 200 API çağrısı/saat
- **Test Modunda**: Sınırlı veri
- **Üretim Modunda**: Daha geniş kapasiteler

## 📊 Analiz Örnekleri

### Engagement Analizi

```python
{
  "total_engagement": 13240,
  "avg_engagement": 294.22,
  "max_engagement": 2340,
  "min_engagement": 45,
  "engagement_std_dev": 567.89
}
```

### Hashtag Analizi

```python
{
  "total_unique_hashtags": 156,
  "avg_hashtags_per_post": 8.5,
  "top_hashtags": {
    "photography": 23,
    "travel": 19,
    "instagram": 17
  }
}
```

### İçerik Kancaları

```python
{
  "total_hooks_analyzed": 45,
  "avg_hook_engagement": 294.22,
  "top_engaging_hooks": [
    {
      "hook": "Bu gördüğünüz yer dünyanın en güzel yerlerinden biri...",
      "engagement": 1234
    }
  ]
}
```

## 🐛 Sorun Giderme

### "Invalid Access Token" Hatası

- Access token'ı `.env` dosyasına doğru şekilde yapıştırdığınızdan emin olun
- Token'ın süresi dolmamış olduğundan kontrol edin
- Yeni bir token oluşturmayı deneyin

### "Business Account ID Gerekli" Hatası

- Instagram hesabını Professional Account'a dönüştürün
- Graph Explorer'da `GET /me?fields=id` çalıştırarak ID'yi bulun

### "Kütüphane Yükleme Hatası"

```bash
# Virtual environment'ın aktif olduğundan emin olun
pip install --upgrade pip
pip install -r requirements.txt
```

## 📝 Lisans

MIT License - Detaylar için LICENSE dosyasına bakın

## 🤝 Katkı

Katkılar memnuniyetle karşılanır! Lütfen:
1. Fork yapın
2. Feature branch oluşturun (`git checkout -b feature/AmazingFeature`)
3. Değişiklikleri commit edin (`git commit -m 'Add some AmazingFeature'`)
4. Branch'e push yapın (`git push origin feature/AmazingFeature`)
5. Pull Request açın

## 📧 İletişim

- GitHub: [@eekoksal](https://github.com/eekoksal)
- Email: iletişim için GitHub profilinize bakın

## 🎯 Gelecek Özellikler

- [ ] Görsel analizi (renk, tema, stil)
- [ ] Duygu analizi (sentiment analysis)
- [ ] Makine öğrenmesi tabanlı içerik önerileri
- [ ] Web dashboard
- [ ] Zamanlı raporlar (otomatik analiz)
- [ ] Rakip analizi
- [ ] İçerik takvimi önerileri

## 🙏 Teşekkürler

- Instagram Graph API dokumentasyonu
- Python community
- Tüm katkı sağlayanlar

---

**Made with ❤️ by Ey Koksal**
