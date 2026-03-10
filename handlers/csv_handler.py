import csv
from .base_handler import BaseHandler

class CSVHandler(BaseHandler):
    def read(self, file_path):
        with open(file_path, 'r', encoding='utf-8', newline='') as f:
            reader = list(csv.reader(f))
        
        # Assume dialogue is in the second column or similar
        # For simplicity, we'll extract all non-empty cells
        texts = []
        for row in reader:
            for cell in row:
                if cell.strip():
                    texts.append(cell)
        
        return reader, texts

    def write(self, file_path, data, translated_texts):
        it = iter(translated_texts)
        translated_data = []
        for row in data:
            new_row = []
            for cell in row:
                if cell.strip():
                    new_row.append(next(it))
                else:
                    new_row.append(cell)
            translated_data.append(new_row)
            
        with open(file_path, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerows(translated_data)
