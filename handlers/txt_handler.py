from .base_handler import BaseHandler

class TXTHandler(BaseHandler):
    def read(self, file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        texts = [line.strip() for line in lines if line.strip()]
        return lines, texts

    def write(self, file_path, data, translated_texts):
        it = iter(translated_texts)
        new_lines = []
        for line in data:
            if line.strip():
                new_lines.append(next(it) + '\n')
            else:
                new_lines.append(line)
                
        with open(file_path, 'w', encoding='utf-8') as f:
            f.writelines(new_lines)
