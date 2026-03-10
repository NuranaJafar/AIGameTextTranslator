from translator import GameTranslator
import json

class MockTranslator(GameTranslator):
    def __init__(self, api_key=None):
        pass
    
    def translate_batch(self, texts, source_lang="English", target_lang="Turkish"):
        # Just append " [TR]" to each string to simulate translation
        return [f"{t} [TR]" for t in texts]

def test_json_translation():
    from handlers.json_handler import JSONHandler
    handler = JSONHandler()
    translator = MockTranslator()
    
    input_file = "sample.json"
    output_file = "sample_tr.json"
    
    data, texts = handler.read(input_file)
    translated = translator.translate_batch(texts)
    handler.write(output_file, data, translated)
    
    with open(output_file, 'r', encoding='utf-8') as f:
        result = json.load(f)
    
    print("JSON Mock Test Sonucu:")
    print(json.dumps(result, indent=4, ensure_ascii=False))

if __name__ == "__main__":
    test_json_translation()
