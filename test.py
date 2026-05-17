import unittest
from clas import *
class TestTextProcessor(unittest.TestCase):

    def test_init_valid_string(self):
        processor = TextProcessor("Агов")
        self.assertEqual(processor.text_chars, ['А', 'г', 'о', 'в'])

    def test_init_invalid_type(self):
        with self.assertRaises(TypeError):
            TextProcessor(["це", "не", "рядок"])

    def test_find_words_invalid_length(self):
        processor = TextProcessor("Що тут?")
        with self.assertRaises(ValueError):
            processor.find_words_in_questions(0)
        with self.assertRaises(ValueError):
            processor.find_words_in_questions(-3)
        with self.assertRaises(ValueError):
            processor.find_words_in_questions("три")

    def test_find_words_no_questions(self):
        processor = TextProcessor("Тут лише розповідні речення. І окличні!")
        self.assertEqual(processor.find_words_in_questions(3), [])

    def test_find_words_basic_search(self):
        processor = TextProcessor("Це текст. Що тут відбувається? Хто тут був, і що він робив?")
        self.assertEqual(processor.find_words_in_questions(3), ['тут', 'Хто', 'був', 'він'])

    def test_find_words_uniqueness_and_case(self):
        processor = TextProcessor("Тут сніг? тут дощ? ТУТ літо?")
        # Перевірка, що "Тут", "тут" і "ТУТ" сприймаються як одне слово
        self.assertEqual(processor.find_words_in_questions(3), ['Тут', "дощ"])

    def test_find_words_ignore_punctuation(self):
        processor = TextProcessor("Сон, ліс, кіт? Так, ні!")
        # Слова довжиною 3 у питанні (розділені комами)
        self.assertEqual(processor.find_words_in_questions(3), ['Сон', 'ліс', 'кіт'])

