import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class GameTranslator:
    def __init__(self, api_key=None, glossary=None):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY bulunamadı. Lütfen .env dosyasına ekleyin.")
        
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        self.glossary = glossary
        self.history = []

    def translate_batch(self, texts, source_lang="English", target_lang="Turkish"):
        if not texts:
            return []
            
        glossary_info = self.glossary.get_prompt_injection() if self.glossary else ""
        history_context = "\nÖnceki diyaloglar (bağlam için):\n" + "\n".join(self.history[-5:]) if self.history else ""

        prompt = f"""
        Aşağıdaki metinler bir bilgisayar oyunundan alınmıştır (BÖLÜM ÇEVİRİSİ). 
        Lütfen bu metinleri {source_lang} dilinden {target_lang} diline çevir.
        
        {glossary_info}
        {history_context}

        Kurallar:
        1. Oyunun atmosferini ve karakterlerin konuşma tarzını koru.
        2. Özel isimleri (karakter adları, yer adları) eğer standart bir karşılığı yoksa değiştirme.
        3. Teknik terimleri (Level, XP, HP vb.) oyun dünyasında yaygın kullanıldığı şekilde bırak veya çevir.
        4. Sadece çeviriyi döndür, her bir metin için yeni bir satır kullan. Satır başına numara veya işaret koyma.
        
        Metinler:
        {chr(10).join(texts)}
        """
        
        response = self.model.generate_content(prompt)
        translated = [t.strip() for t in response.text.strip().split('\n') if t.strip()]
        
        # Update history for next batch context
        if translated:
            self.history.extend(translated[-5:]) # Keep last 5 for context
            
        return translated
