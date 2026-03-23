def main():
    indices = input("Введите номера слов через пробел: ").split()
    sentence = input("Введите предложение: ")

    words = sentence.split()

    new_words = []
    for idx_str in indices:
        idx = int(idx_str) - 1
        if 0 <= idx < len(words):
            new_words.append(words[idx])

    result = ' '.join(new_words)

    if result:
        result = result[0].upper() + result[1:]

    print(result)


if __name__ == "__main__":
    main()