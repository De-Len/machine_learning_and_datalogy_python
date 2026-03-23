def main():
    heights = []

    while True:
        height = input("Введите рост (или '!' для завершения): ")

        if height == '!':
            break

        try:
            h = int(height)
            if 150 <= h <= 190:
                heights.append(h)
        except ValueError:
            print("Ошибка: введите число или '!'")

    if heights:
        print(len(heights))
        print(f"{min(heights)} {max(heights)}")
    else:
        print("0")
        print("Нет подходящих кандидатов")


if __name__ == "__main__":
    main()