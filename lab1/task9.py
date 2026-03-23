def main():
    s = input("Введите строку: ")

    first = s.find('f')
    last = s.rfind('f')

    if first == -1:
        pass
    elif first == last:
        print(first)
    else:
        print(first, last)


if __name__ == "__main__":
    main()