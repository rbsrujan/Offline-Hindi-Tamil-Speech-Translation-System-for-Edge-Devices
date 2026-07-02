from indicnlp.transliterate.unicode_transliterate import UnicodeIndicTransliterator

text = "ऎऩ् पॆयर् प्रुचम्."

tamil = UnicodeIndicTransliterator.transliterate(
    text,
    "hi",
    "ta"
)

print(tamil)
