import random
import string
from abc import ABC, abstractmethod

import nltk

nltk.download('words')


class PasswordGenerator(ABC):
    """
    Password Generator parent class.
    """
    @abstractmethod
    def generate(self):
        pass


class PinGenerator(PasswordGenerator):
    """
    Class for Generate a Pin password.
    """
    def __init__(self, length):
        self.length = length

    def generate(self):
        """
        Generates a password with defined digits in defined length.
        :return: Pin password.
        :rtype: str
        """
        return ''.join([random.choice(string.digits) for _ in range(self.length)])
    

class RandomPasswordGenerator(PasswordGenerator):
    """
    Class for generate a Random password.
    """
    def __init__(self, length=8, include_numbers=False, include_symbols=False):
        self.length = length
        self.characters = string.ascii_letters
        self.include_numbers = include_numbers
        self.include_symbols = include_symbols

        if self.include_numbers:
            self.characters += string.digits
        if self.include_symbols:
            self.characters += string.punctuation
    
    def generate(self):
        """
        Creates a random password with specified charachters.
        :rtype: string
        """
        while True:
            password = ''.join([random.choice(self.characters) for _ in range(self.length)])
            
            # When there is no number in password but we wanted to have numbers in it, we generate it again
            if self.include_numbers and not any(char in string.digits for char in password):
                continue
            
            # When there is no symbol in password but we wanted to have symbols in it, we generate it again
            if self.include_symbols and not any(char in string.punctuation for char in password):
                continue
        
            return password


class MemorablePasswordGenerator(PasswordGenerator):
    """
    Creates a Memborable password with specified words.
    """
    def __init__(self,
                num_of_words=4,
                separator: str = '-',
                capitalization: bool = False,
                vocabulary: list = None
                ):
        if vocabulary is None:
            vocabulary = nltk.corpus.words.words()

        self.vocabulary = vocabulary
        self.num_of_words = num_of_words
        self.capitalization = capitalization
        self.separator = separator

    def generate(self):
        """Generates a memorable password with specified words and other features.

        :return:
        :rtype: string
        """
        password_words = [random.choice(self.vocabulary) for _ in range(self.num_of_words)]
        if self.capitalization:
            password_words = [word.upper() if random.choice([True, False]) else word.lower() for word in password_words]
        
        return self.separator.join(password_words)
