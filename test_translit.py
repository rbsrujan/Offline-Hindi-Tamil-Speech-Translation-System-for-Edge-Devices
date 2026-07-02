from indicnlp.transliterate.unicode_transliterate import UnicodeIndicTransliterator

text = "வணக்கம்"

result = UnicodeIndicTransliterator.transliterate(
    text,
    "ta",
    "hi"
)

print(result)