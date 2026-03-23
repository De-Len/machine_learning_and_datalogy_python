def main():
    numbers = list(map(int, input("Введите числа через пробел: ").split()))
    print(len(set(numbers)))

if __name__ == "__main__":
    main()