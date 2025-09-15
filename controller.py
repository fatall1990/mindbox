from area_calculation import area_circle, area_triangle


def control():
    print("Программа расчета площадей фигур")
    while True:
        print("Что вы хотите сделать?\n"
              "1 - Рассчитать площадь треугольника\n"
              "2 - Рассчитать площадь круга\n"
              "3 - выход\n")
        choice = input("Ваш выбор: ")
        match(choice):
            case "1" :
                sides = []
                try:
                    for i in range(3):
                        side = int(input(f"Введите {i+1}-ю сторону треугольника в см: "))
                        sides.append(side)
                    print(area_triangle(*sides))
                except ValueError as e:
                    print(f"Ошибка {e}. Введите корректные данные")
            case "2":
                try:
                    radius = int(input("Введите радиус круга в см: "))
                    print(area_circle(radius))
                except ValueError as e:
                    print(f"Ошибка {e}. Введите корректные данные")
            case "3":
                print("До свидание")
                break
            case _:
                print("Выберите корректный пункт")
                continue

if __name__ == "__main__":
    control()