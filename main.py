from clas import *

text_input = "Цей текст для перевірки. Що тут відбувається? Нічого особливого! Хто тут був, і що він робив? Агов."
target_length = 3

processor = TextProcessor(text_input)

result_words = processor.find_words_in_questions(target_length)

print("Початковий текст: " + text_input)
print("Шукана довжина слова: " + str(target_length))
print("Результат (слова без повторень у питальних реченнях):", result_words)