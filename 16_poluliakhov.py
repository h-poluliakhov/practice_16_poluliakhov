import math

lang = "uk"

RED = "\033[31m"
BLUE = "\033[34m"
RESET = "\033[0m"

def color(text, code):
    return f"{code}{text}{RESET}"

def format_number(value, digits=3):
    text = f"{round(value, digits):.{digits}f}"
    text = text.rstrip("0").rstrip(".")
    return text.replace(".", ",")

def read_coordinates():
    values = input("Введіть координати точки A(x, y): ").replace(",", ".").split()
    if len(values) != 2:
        raise ValueError
    return float(values[0]), float(values[1])

try:
    x, y = read_coordinates()
    r = float(input("Введіть радіус окружності R: ").replace(",", "."))

    if r <= 0:
        print("Некоректний радіус!")
    else:
        distance = math.sqrt(x ** 2 + y ** 2)

        x_text = format_number(x)
        y_text = format_number(y)
        r_text = format_number(r)
        distance_text = format_number(distance)

        print(f"Відстань до точки A({color(x_text, BLUE)}, {color(y_text, BLUE)}): {color(distance_text, RED)}")

        if distance < r:
            print(f"Точка A({color(x_text, BLUE)}, {color(y_text, BLUE)}) знаходиться всередині окружності радіуса {color(r_text, BLUE)}")
        elif distance == r:
            print(f"Точка A({color(x_text, BLUE)}, {color(y_text, BLUE)}) знаходиться на окружності радіуса {color(r_text, BLUE)}")
        else:
            print(f"Точка A({color(x_text, BLUE)}, {color(y_text, BLUE)}) не знаходиться всередині окружності радіуса {color(r_text, BLUE)}")

except ValueError:
    print("Некоректні дані!")