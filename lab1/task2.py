def main():
    str1 = input("Введите первую строку: ")
    str2 = input("Введите вторую строку: ")

    if (str1 == "да" or str1 == "нет") and (str2 == "да" or str2 == "нет"):
        print("ВЕРНО")
    else:
        print("НЕВЕРНО")


if __name__ == "__main__":
    main()