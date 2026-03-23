def triangle(a, b, c):
    if (a + b > c) and (a + c > b) and (b + c > a):
        print("Это треугольник")
    else:
        print("Это не треугольник")

def main():
    a, b, c = map(int, input("Введите три числа через пробел: ").split())
    triangle(a, b, c)

if __name__ == "__main__":
    main()