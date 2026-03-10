import os
import argparse
from tqdm import tqdm
from translator import GameTranslator
from handlers.json_handler import JSONHandler
from handlers.csv_handler import CSVHandler
from handlers.txt_handler import TXTHandler
from handlers.rpy_handler import RPYHandler
from glossary import Glossary
from cache import TranslationCache

def get_handler(file_path):
    ext = os.path.splitext(file_path)[1].lower()
    if ext == '.json': return JSONHandler()
    elif ext == '.csv': return CSVHandler()
    elif ext == '.txt': return TXTHandler()
    elif ext == '.rpy': return RPYHandler()
    raise ValueError(f"Desteklenmeyen dosya formatı: {ext}")

def main():
    parser = argparse.ArgumentParser(description="AI Destekli Gelişmiş Oyun Çeviri Aracı")
    parser.add_argument("input", help="Çevrilecek dosya yolu")
    parser.add_argument("--output", help="Çıktı dosya yolu")
    parser.add_argument("--api-key", help="Gemini API anahtarı")
    parser.add_argument("--batch-size", type=int, default=10, help="Her seferinde kaç satır çevrilsin")
    
    args = parser.parse_args()
    if not args.output:
        base, ext = os.path.splitext(args.input)
        args.output = f"{base}_tr{ext}"
        
    try:
        glossary = Glossary()
        cache = TranslationCache()
        handler = get_handler(args.input)
        translator = GameTranslator(api_key=args.api_key, glossary=glossary)
        
        print(f"📖 Dosya okunuyor: {args.input}")
        original_data, texts_to_translate = handler.read(args.input)
        
        if not texts_to_translate:
            print("❌ Çevrilecek metin bulunamadı.")
            return

        print(f"✅ {len(texts_to_translate)} metin bulundu. {args.batch_size}'li paketler halinde çevriliyor...")
        
        translated_texts = []
        for i in tqdm(range(0, len(texts_to_translate), args.batch_size)):
            batch = texts_to_translate[i:i+args.batch_size]
            
            # Use cache
            batch_translated = []
            to_api = []
            api_indices = []
            
            for idx, text in enumerate(batch):
                cached = cache.get(text)
                if cached:
                    batch_translated.append(cached)
                else:
                    batch_translated.append(None) # Placeholder
                    to_api.append(text)
                    api_indices.append(idx)
            
            if to_api:
                res = translator.translate_batch(to_api)
                # Ensure res length matches to_api
                if len(res) >= len(to_api):
                    for j, r in enumerate(res[:len(to_api)]):
                        batch_translated[api_indices[j]] = r
                        cache.set(to_api[j], r)
                else:
                    # Fallback for failed batch
                    for j in api_indices:
                        batch_translated[j] = batch[j] # Keep original on failure
            
            translated_texts.extend(batch_translated)
        
        print(f"💾 Kaydediliyor: {args.output}")
        handler.write(args.output, original_data, translated_texts)
        print("🚀 İşlem başarıyla tamamlandı!")
        
    except Exception as e:
        print(f"⚠️ Hata: {e}")

if __name__ == "__main__":
    main()
