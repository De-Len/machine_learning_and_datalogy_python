def main():
    text = input("Введите текст: ")
    words = text.split()

    word_count = {}
    result = []

    for word in words:
        count = word_count.get(word, 0)
        result.append(str(count))
        word_count[word] = count + 1

    print(' '.join(result))


if __name__ == "__main__":
    main()