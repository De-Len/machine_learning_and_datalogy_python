def main():
    while True:
        password1 = input("Введите пароль: ")
        password2 = input("Подтвердите пароль: ")

        if len(password1) < 8:
            print("Короткий!")
            continue

        if "123" in password1:
            print("Простой!")
            continue

        if password1 != password2:
            print("Различаются.")
            continue

        print("OK")
        break


if __name__ == "__main__":
    main()