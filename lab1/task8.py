def main():
    s = input("Введите строку: ")

    if len(s) >= 3:
        print(s[2])
    else:
        print("Строка слишком короткая")

    if len(s) >= 2:
        print(s[-2])
    else:
        print("Строка слишком короткая")

    print(s[:5])
    print(s[:-2])
    print(s[::2])
    print(s[1::2])
    print(s[::-1])
    print(s[::-2])
    print(len(s))


if __name__ == "__main__":
    main()