def main():
    numbers = list(map(int, input("Введите числа через пробел: ").split()))

    for i in range(1, len(numbers)):
        if numbers[i] > numbers[i - 1]:
            print(numbers[i])


if __name__ == "__main__":
    main()