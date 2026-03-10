import gradio as gr
import os
import json
import pandas as pd
from main import get_handler
from translator import GameTranslator
from glossary import Glossary
from cache import TranslationCache

def translate_system(file_obj, api_key, batch_size, progress=gr.Progress()):
    if not file_obj:
        return "Lütfen bir dosya seçin.", None
    if not api_key:
        return "API Anahtarı gereklidir.", None
    
    file_path = file_obj.name
    base, ext = os.path.splitext(file_path)
    output_path = f"{base}_tr{ext}"
    
    try:
        progress(0, desc="Başlatılıyor...")
        glossary = Glossary()
        cache = TranslationCache()
        handler = get_handler(file_path)
        translator = GameTranslator(api_key=api_key, glossary=glossary)
        
        progress(0.1, desc="Dosya okunuyor...")
        original_data, texts_to_translate = handler.read(file_path)
        
        if not texts_to_translate:
            return "❌ Çevrilecek metin bulunamadı.", None

        total = len(texts_to_translate)
        translated_texts = []
        
        for i in range(0, total, int(batch_size)):
            batch = texts_to_translate[i:i+int(batch_size)]
            batch_translated = []
            to_api = []
            api_indices = []
            
            # Progress update
            prog_val = 0.1 + (0.8 * (i / total))
            progress(prog_val, desc=f"Çevriliyor: {i}/{total}")
            
            for idx, text in enumerate(batch):
                cached = cache.get(text)
                if cached:
                    batch_translated.append(cached)
                else:
                    batch_translated.append(None)
                    to_api.append(text)
                    api_indices.append(idx)
            
            if to_api:
                res = translator.translate_batch(to_api)
                if len(res) >= len(to_api):
                    for j, r in enumerate(res[:len(to_api)]):
                        batch_translated[api_indices[j]] = r
                        cache.set(to_api[j], r)
                else:
                    for j in api_indices:
                        batch_translated[j] = batch[j]
            
            translated_texts.extend(batch_translated)
        
        progress(0.95, desc="Kaydediliyor...")
        handler.write(output_path, original_data, translated_texts)
        
        return f"🚀 Başarıyla tamamlandı!\nToplam metin: {total}\nÇıktı: {os.path.basename(output_path)}", output_path
        
    except Exception as e:
        return f"⚠️ Hata: {str(e)}", None

def get_glossary_data():
    glossary = Glossary()
    return [[k, v] for k, v in glossary.terms.items()]

def add_glossary_term(orig, trans):
    if not orig or not trans:
        return get_glossary_data(), "Lütfen her iki alanı da doldurun."
    glossary = Glossary()
    glossary.add_term(orig, trans)
    return get_glossary_data(), f"'{orig}' eklendi."

def clear_cache():
    cache_path = "cache.json"
    if os.path.exists(cache_path):
        os.remove(cache_path)
        return "Önbellek temizlendi."
    return "Önbellek zaten boş."

def get_cache_stats():
    cache = TranslationCache()
    return f"Önbellekte {len(cache.cache)} kayıtlı çeviri bulunuyor."

# UI Construction
with gr.Blocks(title="AI Game Translator", theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🎮 AI Oyun Çeviri Aracı")
    
    with gr.Tabs():
        # TAB 1: Translation
        with gr.Tab("🚀 Çeviri"):
            with gr.Row():
                with gr.Column(scale=1):
                    # Load API key from env if available
                    env_api_key = os.getenv("GEMINI_API_KEY", "")
                    api_input = gr.Textbox(
                        label="Gemini API Key", 
                        placeholder="API anahtarınızı .env dosyasına ekleyin veya buraya girin...", 
                        type="password",
                        value=env_api_key
                    )
                    file_input = gr.File(label="Oyun Dosyası Seç (JSON)", file_types=[".json"])
                    batch_slider = gr.Slider(minimum=1, maximum=50, value=10, step=1, label="Paket Boyutu")
                    translate_btn = gr.Button("Çeviriyi Başlat", variant="primary")
                
                with gr.Column(scale=1):
                    output_log = gr.Textbox(label="İşlem Durumu", lines=10, interactive=False)
                    download_file = gr.File(label="Çevrilmiş Dosyayı İndir", visible=False)
            
            translate_btn.click(
                translate_system, 
                inputs=[file_input, api_input, batch_slider], 
                outputs=[output_log, download_file]
            ).then(lambda x: gr.update(visible=True) if x else gr.update(visible=False), inputs=download_file, outputs=download_file)

        # TAB 2: Glossary
        with gr.Tab("📖 Sözlük"):
            gr.Markdown("### Özel Terim Yönetimi")
            with gr.Row():
                with gr.Column():
                    orig_term = gr.Textbox(label="Orijinal Terim")
                    trans_term = gr.Textbox(label="Çeviri Karşılığı")
                    add_btn = gr.Button("Ekle / Güncelle")
                
                with gr.Column():
                    glossary_table = gr.DataFrame(
                        headers=["Orijinal", "Çeviri"],
                        value=get_glossary_data(),
                        interactive=False
                    )
            
            status_msg = gr.Markdown()
            add_btn.click(add_glossary_term, inputs=[orig_term, trans_term], outputs=[glossary_table, status_msg])

        # TAB 3: Cache
        with gr.Tab("💾 Önbellek"):
            gr.Markdown("### Çeviri Önbelleği")
            cache_status = gr.Markdown(get_cache_stats())
            clear_btn = gr.Button("Önbelleği Temizle", variant="stop")
            
            clear_btn.click(clear_cache, outputs=cache_status).then(get_cache_stats, outputs=cache_status)

if __name__ == "__main__":
    demo.launch()
