def main():
    list1 = list(map(int, input("Введите первый список чисел: ").split()))
    list2 = list(map(int, input("Введите второй список чисел: ").split()))

    common_count = len(set(list1) & set(list2))
    print(common_count)


if __name__ == "__main__":
    main()