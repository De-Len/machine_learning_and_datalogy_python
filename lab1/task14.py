def main():
    numbers = list(map(int, input("Введите числа через пробел: ").split()))

    for i in range(0, len(numbers) - 1, 2):
        numbers[i], numbers[i + 1] = numbers[i + 1], numbers[i]

    print(' '.join(map(str, numbers)))


if __name__ == "__main__":
    main()