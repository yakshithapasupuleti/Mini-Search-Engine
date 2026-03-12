import os
import re
from collections import defaultdict

class MiniSearchEngine:

    def __init__(self):
        self.index = defaultdict(dict)
        self.files = []

    def index_files(self, folder):
        for file in os.listdir(folder):
            if file.endswith(".txt"):
                path = os.path.join(folder, file)
                self.files.append(path)

                with open(path, "r", encoding="utf-8") as f:
                    text = f.read().lower()
                    words = re.findall(r'\w+', text)

                    for word in words:
                        if path not in self.index[word]:
                            self.index[word][path] = 0
                        self.index[word][path] += 1

        print("Indexing completed.")

    def keyword_search(self, keyword):
        keyword = keyword.lower()

        if keyword not in self.index:
            print("No results found.")
            return

        results = self.index[keyword]

        print("\nSearch Results (Ranked):")
        ranked = sorted(results.items(), key=lambda x: x[1], reverse=True)

        for file, score in ranked:
            print(f"{file}  (score: {score})")

    def phrase_search(self, phrase):
        phrase = phrase.lower()

        print("\nPhrase Search Results:")

        found = False

        for file in self.files:
            with open(file, "r", encoding="utf-8") as f:
                text = f.read().lower()

                if phrase in text:
                    print(file)
                    found = True

        if not found:
            print("No phrase found.")

engine = MiniSearchEngine()
folder = input("Enter folder path containing text files: ")
engine.index_files(folder)

while True:

    print("\n1. Keyword Search")
    print("2. Phrase Search")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        keyword = input("Enter keyword: ")
        engine.keyword_search(keyword)

    elif choice == "2":
        phrase = input("Enter phrase: ")
        engine.phrase_search(phrase)

    elif choice == "3":
        print("Exiting search engine")
        break

    else:
        print("Invalid choice")