def main():
    n = int(input("Введите количество пар: "))

    synonyms = {}

    for i in range(n):
        pair = input(f"Введите пару {i + 1}: ").split()
        synonyms[pair[0]] = pair[1]
        synonyms[pair[1]] = pair[0]

    word = input("Введите слово для поиска синонима: ")

    if word in synonyms:
        print(synonyms[word])
    else:
        print("Слово не найдено")


if __name__ == "__main__":
    main()