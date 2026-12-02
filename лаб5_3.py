text = " CYBER SECURITY "

clean_text = text.strip()

print("Початковий текст:", text)
print("Очищений текст:", clean_text)
print("Верхній регістр:", clean_text.upper())
print("Нижній регістр:", clean_text.lower())
print("Кількість входжень CYBER:", clean_text.count("CYBER"))
print("Індекс першого входження CYBER:", clean_text.find("CYBER"))

new_text = clean_text.replace("CYBER", "DIGITAL")
print("Результат заміни:", new_text)

words = clean_text.split()
print("Список слів:", words)
print("Кількість слів:", len(words))

joined_text = "-".join(words)
print("Слова через дефіс:", joined_text)
