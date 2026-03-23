def main():
    login = input("Введите логин: ")
    email = input("Введите резервный адрес: ")

    if '@' not in login and '@' in email:
        print("Корректные данные")
    else:
        print("Некорректные данные")


if __name__ == "__main__":
    main()