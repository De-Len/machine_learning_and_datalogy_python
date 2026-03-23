def main():
    my_list = [1, 5, 2, 8, 3, 9, 4, 7]
    result1 = [x for x in my_list if x < 5]
    print(f"1. Элементы меньше 5: {result1}")

    result2 = [x / 2 for x in my_list]
    print(f"2. Элементы деленные на 2: {result2}")

    result3 = [x * 2 for x in my_list if x > 17]
    print(f"3. Элементы > 17 умноженные на 2: {result3}")

    n = int(input("Введите число: "))
    result4 = [i ** 2 for i in range(n + 1)]
    print(f"4. Квадраты чисел от 0 до {n}: {result4}")

    numbers = list(map(int, input("Введите числа через пробел: ").split()))
    squares = [x ** 2 for x in numbers]
    print(f"5. Квадраты чисел: {' '.join(map(str, squares))}")

    result6 = [x ** 2 for x in numbers if x % 2 != 0 and (x ** 2) % 10 != 9]
    print(f"6. Квадраты нечетных чисел (не заканчивающиеся на 9): {result6}")


if __name__ == "__main__":
    main()