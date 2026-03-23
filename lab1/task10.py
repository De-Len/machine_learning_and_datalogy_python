def main():
    previous_word = None
    current_word = None

    while True:
        current_word = input("Введите слово: ")

        if previous_word is not None:
            if current_word[0] != previous_word[-1]:
                print(current_word)
                break

        previous_word = current_word


if __name__ == "__main__":
    main()