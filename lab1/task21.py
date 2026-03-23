def main():
    n = int(input("Введите количество записей: "))

    votes = {}

    for i in range(n):
        entry = input(f"Введите запись {i + 1}: ").split()
        candidate = entry[0]
        votes_count = int(entry[1])

        votes[candidate] = votes.get(candidate, 0) + votes_count

    for candidate in sorted(votes.keys()):
        print(f"{candidate} {votes[candidate]}")


if __name__ == "__main__":
    main()