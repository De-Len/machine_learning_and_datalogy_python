def main():
    path = input("Введите путь улитки: ")

    if not path:
        return

    draw_char = path[0]
    moves = path[1:]

    x, y = 0, 0
    min_x, max_x = 0, 0
    min_y, max_y = 0, 0

    points = [(x, y)]

    for move in moves:
        if move == '<':
            x -= 1
        elif move == '>':
            x += 1
        elif move == 'V':
            y += 1

        points.append((x, y))
        min_x = min(min_x, x)
        max_x = max(max_x, x)
        min_y = min(min_y, y)
        max_y = max(max_y, y)

    width = max_x - min_x + 1
    height = max_y - min_y + 1
    grid = [[' ' for _ in range(width)] for _ in range(height)]

    for i, (px, py) in enumerate(points):
        grid[py - min_y][px - min_x] = draw_char

    for row in grid:
        print(''.join(row))


if __name__ == "__main__":
    main()