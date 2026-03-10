import json
import os
import hashlib

class TranslationCache:
    def __init__(self, file_path="cache.json"):
        self.file_path = file_path
        self.cache = {}
        self.load()

    def _hash(self, text):
        return hashlib.md5(text.encode('utf-8')).hexdigest()

    def load(self):
        if os.path.exists(self.file_path):
            with open(self.file_path, 'r', encoding='utf-8') as f:
                self.cache = json.load(f)

    def save(self):
        with open(self.file_path, 'w', encoding='utf-8') as f:
            json.dump(self.cache, f, ensure_ascii=False, indent=4)

    def get(self, text):
        return self.cache.get(self._hash(text))

    def set(self, text, translated):
        self.cache[self._hash(text)] = translated
        self.save()
