class TextProcessor:
    def __init__(self, text):
        if type(text) is not str:
            raise TypeError("Помилка: текст повинен бути рядком.")


        self.text_chars = []
        for char in text:
            self.text_chars.append(char)

    def find_words_in_questions(self, target_length):
        if type(target_length) is not int or target_length <= 0:
            raise ValueError("Помилка: довжина слова має бути додатним цілим числом.")

        unique_words_chars = []
        current_sentence_words = []
        current_word = []

        for char in self.text_chars:
            is_letter = ('a' <= char <= 'z') or ('A' <= char <= 'Z') or \
                        ('а' <= char <= 'я') or ('А' <= char <= 'Я') or \
                        char in ['і', 'І', 'ї', 'Ї', 'є', 'Є', 'ґ', 'Ґ']

            if is_letter:
                current_word.append(char)
            else:
                if len(current_word) > 0:
                    current_sentence_words.append(current_word)
                    current_word = []

                if char == '?':
                    for word_chars in current_sentence_words:
                        if len(word_chars) == target_length:
                            if self._is_unique(word_chars, unique_words_chars):
                                unique_words_chars.append(word_chars)
                    current_sentence_words = []

                elif char == '.' or char == '!':
                    current_sentence_words = []


        result_strings = []
        for word_chars in unique_words_chars:
            result_word = ""
            for c in word_chars:
                result_word += c
            result_strings.append(result_word)

        return result_strings

    def _is_unique(self, new_word, existing_words):
        lower_new = [char.lower() for char in new_word]
        lower_existing = [[char.lower() for char in word] for word in existing_words]

        return lower_new not in lower_existing

