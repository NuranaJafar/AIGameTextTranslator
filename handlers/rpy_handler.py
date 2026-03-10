import re
from .base_handler import BaseHandler

class RPYHandler(BaseHandler):
    def read(self, file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        # Match Ren'Py dialogue lines: say "text" or character "text"
        dialogue_pattern = re.compile(r'(.*")([^"]+)(".*)')
        
        texts = []
        for line in lines:
            match = dialogue_pattern.search(line)
            if match:
                texts.append(match.group(2))
        
        return lines, texts

    def write(self, file_path, data, translated_texts):
        it = iter(translated_texts)
        dialogue_pattern = re.compile(r'(.*")([^"]+)(".*)')
        
        new_lines = []
        for line in data:
            match = dialogue_pattern.search(line)
            if match:
                translated = next(it)
                new_line = match.group(1) + translated + match.group(3) + '\n'
                new_lines.append(new_line)
            else:
                new_lines.append(line)
                
        with open(file_path, 'w', encoding='utf-8') as f:
            f.writelines(new_lines)
