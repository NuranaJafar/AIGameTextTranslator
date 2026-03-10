import json
import os

class Glossary:
    def __init__(self, file_path="glossary.json"):
        self.file_path = file_path
        self.terms = {}
        self.load()

    def load(self):
        if os.path.exists(self.file_path):
            with open(self.file_path, 'r', encoding='utf-8') as f:
                self.terms = json.load(f)

    def save(self):
        with open(self.file_path, 'w', encoding='utf-8') as f:
            json.dump(self.terms, f, ensure_ascii=False, indent=4)

    def add_term(self, original, translated):
        self.terms[original] = translated
        self.save()

    def get_prompt_injection(self):
        if not self.terms:
            return ""
        
        injection = "\nLütfen aşağıdaki terimler için bu özel çevirileri kullan:\n"
        for orig, trans in self.terms.items():
            injection += f"- {orig} -> {trans}\n"
        return injection
