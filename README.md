# 🎮 Oyun Çeviri Aracı

Hikayeli oyunlar için yapay zeka destekli çeviri yama aracı. JSON dosyalarını okuyup, placeholder'ları koruyarak otomatik çeviri yapar.

## ✨ Özellikler

- 📁 **JSON Format Desteği**: Oyun içi JSON dosyaları için optimize edilmiş çeviri.
- 🔒 **Placeholder Koruma**: Oyun içi değişkenleri, renk kodlarını korur.
- 🤖 **Zeka Desteği**: Google Gemini AI modelini kullanır.
- 💾 **Önbellek (Cache)**: Aynı metinleri tekrar çevirmeyerek zaman ve API kotası tasarrufu sağlar.
- 📖 **Sözlük (Glossary)**: Özel karakter adları veya terimler için sabit çeviriler tanımlamanıza olanak tanır.
- 🖥️ **Gradio GUI**: Kullanıcı dostu, sekmeli grafik arayüz.

## 🚀 Kurulum

1. **Repoyu klonlayın veya indirin**:
   ```bash
   cd AI
   ```

2. **Gereksinimleri yükleyin**:
   ```bash
   pip install -r requirements.txt
   ```

3. **API Anahtarını Hazırlayın**:
   - `.env` dosyasını açın (eğer yoksa `.env.example` dosyasını `.env` olarak kopyalayın).
   - `GEMINI_API_KEY=api_anahtariniz` satırındaki `api_anahtariniz` kısmına kendi Gemini API anahtarınızı yapıştırın.

4. **Uygulamayı Çalıştırın**:
   ```bash
   python gui.py
   ```

## 🛠️ Nasıl Kullanılır?

1. **Çeviri Sekmesi**: Çevirmek istediğiniz `.json` dosyasını yükleyin, paket boyutunu ayarlayın ve "Çeviriyi Başlat" butonuna basın. İşlem bittiğinde çevrilmiş dosyayı indirebilirsiniz.
2. **Sözlük Sekmesi**: Sabit kalmasını veya özel çevrilmesini istediğiniz terimleri ekleyin.
3. **Önbellek Sekmesi**: Mevcut çeviri hafızasını kontrol edin veya temizleyin.
