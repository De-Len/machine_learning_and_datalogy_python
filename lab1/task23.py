def main():
    numbers = list(map(int, input("Введите числа через пробел: ").split()))
    result = '\n'.join(['*' * num for num in numbers])
    print(result)

if __name__ == "__main__":
    main()