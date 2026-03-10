import json
from .base_handler import BaseHandler

class JSONHandler(BaseHandler):
    def read(self, file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Flatten the JSON to find all strings (simple version)
        texts = []
        def extract_texts(obj):
            if isinstance(obj, str):
                texts.append(obj)
            elif isinstance(obj, dict):
                for v in obj.values():
                    extract_texts(v)
            elif isinstance(obj, list):
                for item in obj:
                    extract_texts(item)
        
        extract_texts(data)
        return data, texts

    def write(self, file_path, data, translated_texts):
        # Map translated texts back to data structure
        # This is a simplified implementation
        it = iter(translated_texts)
        def replace_texts(obj):
            if isinstance(obj, str):
                return next(it)
            elif isinstance(obj, dict):
                return {k: replace_texts(v) for k, v in obj.items()}
            elif isinstance(obj, list):
                return [replace_texts(item) for item in obj]
            return obj
        
        translated_data = replace_texts(data)
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(translated_data, f, ensure_ascii=False, indent=4)
