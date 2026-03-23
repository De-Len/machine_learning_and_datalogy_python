def main():
    word = input("Введите слово: ")
    result = ""

    for i, letter in enumerate(word):
        position = i + 1
        result += letter * position

    print(result)


if __name__ == "__main__":
    main()