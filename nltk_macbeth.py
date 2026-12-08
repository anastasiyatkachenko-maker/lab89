import string

import matplotlib.pyplot as plt
import nltk
from nltk.corpus import gutenberg, stopwords
from nltk.probability import FreqDist
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.tokenize import word_tokenize

for resource in ("gutenberg", "punkt", "punkt_tab", "stopwords", "wordnet"):
    nltk.download(resource, quiet=True)

# Завдання 3: кількість слів і унікальних слів 
FILE_ID = "shakespeare-macbeth.txt"          # варіант 17
text = gutenberg.raw(FILE_ID)
tokens = [t.lower() for t in word_tokenize(text)]

total_tokens = len(tokens)
unique_tokens = len(set(tokens))
only_words = [t for t in tokens if t.isalpha()]

print(f"Текст: {FILE_ID}")
print(f"Кількість токенів (слова + розділові знаки): {total_tokens}")
print(f"Кількість унікальних токенів: {unique_tokens}")
print(f"Кількість слів (без розділових знаків): {len(only_words)}")
print(f"Кількість унікальних слів: {len(set(only_words))}")
print(f"Частка унікальних слів: {len(set(only_words)) / len(only_words):.2%}")

# Завдання 4: 10 найуживаніших слів + стовпчаста діаграма
fdist = FreqDist(tokens)
top10 = fdist.most_common(10)
print("\n10 найуживаніших слів (до очищення):")
for word, count in top10:
    print(f"{word!r:>8} : {count}")

words, counts = zip(*top10)
plt.figure(figsize=(9, 5))
plt.bar(words, counts, color="steelblue")
plt.title("10 найуживаніших слів у тексті (до очищення)")
plt.xlabel("Слово")
plt.ylabel("Кількість")
plt.tight_layout()
plt.savefig("task4_top10.png", dpi=150)
plt.close()

# Завдання 5: видалення стоп-слів і пунктуації
stop_words = set(stopwords.words("english"))
clean_tokens = [
    t for t in tokens
    if t not in string.punctuation and t.isalpha() and t not in stop_words
]
print(f"\nКількість слів після очищення: {len(clean_tokens)}")

fdist_clean = FreqDist(clean_tokens)
top10_clean = fdist_clean.most_common(10)
print("10 найуживаніших слів (після очищення):")
for word, count in top10_clean:
    print(f"{word!r:>10} : {count}")

words, counts = zip(*top10_clean)
plt.figure(figsize=(9, 5))
plt.bar(words, counts, color="seagreen")
plt.title("10 найуживаніших слів без стоп-слів і пунктуації")
plt.xlabel("Слово")
plt.ylabel("Кількість")
plt.tight_layout()
plt.savefig("task5_top10_clean.png", dpi=150)
plt.close()

# Завдання 6: лематизація та стемінг
lemmatizer = WordNetLemmatizer()
stemmer = PorterStemmer()

lemmas = [lemmatizer.lemmatize(t) for t in clean_tokens]
stems = [stemmer.stem(t) for t in clean_tokens]

print("\n10 найуживаніших слів після лематизації (WordNetLemmatizer):")
for word, count in FreqDist(lemmas).most_common(10):
    print(f"{word!r:>10} : {count}")

print("\n10 найуживаніших слів після стемінгу (PorterStemmer):")
for word, count in FreqDist(stems).most_common(10):
    print(f"{word!r:>10} : {count}")