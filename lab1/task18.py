def main():
    n = int(input("Введите количество строк: "))

    all_words = set()

    for i in range(n):
        line = input(f"Введите строку {i + 1}: ")
        words = line.split()
        all_words.update(words)

    print(f"Количество различных слов: {len(all_words)}")


if __name__ == "__main__":
    main()