def main():
    height = int(input("Введите высоту пирамиды: "))

    for i in range(1, height + 1):
        stars = '*' * (2 * i - 1)
        spaces = ' ' * (height - i)
        print(spaces + stars)


if __name__ == "__main__":
    main()