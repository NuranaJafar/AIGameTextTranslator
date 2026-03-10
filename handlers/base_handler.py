from abc import ABC, abstractmethod

class BaseHandler(ABC):
    @abstractmethod
    def read(self, file_path):
        """Read the file and return a list of text strings or a structured object."""
        pass

    @abstractmethod
    def write(self, file_path, data, translated_texts):
        """Write the translated texts back to the file format."""
        pass
