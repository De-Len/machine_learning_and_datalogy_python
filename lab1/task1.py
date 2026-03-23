def main():
    film_name = input("Введите название фильма: ")
    cinema_name = input("Введите название кинотеатра: ")
    session_time = input("Введите время сеанса: ")
    print(f'Билет на "{film_name}" в "{cinema_name}" на {session_time} забронирован.')

if __name__ == "__main__":
    main()