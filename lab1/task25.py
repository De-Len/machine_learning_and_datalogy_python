def palindrome(s):
    clean_s = ''.join(s.split()).lower()

    if clean_s == clean_s[::-1]:
        return "Палиндром"
    else:
        return "Не палиндром"


def main():
    text = input("Введите строку для проверки: ")
    result = palindrome(text)
    print(result)


if __name__ == "__main__":
    main()