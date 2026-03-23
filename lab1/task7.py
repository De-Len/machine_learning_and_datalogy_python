def main():
    n = int(input("Введите число N: "))

    current_num = 1
    row_length = 1

    while current_num <= n:
        row = []
        for j in range(row_length):
            if current_num <= n:
                row.append(str(current_num))
                current_num += 1
            else:
                break

        print(''.join(row))
        row_length += 1


if __name__ == "__main__":
    main()