"""
Maxim Frolov
405
le code si dessous calcule le nombre de mot
"""


def word_count(text):
    words = text.split()
    return len(words)


user_string = input("Ecris texte ici:")
print(f"nombre de mot: {word_count(user_string)}")
