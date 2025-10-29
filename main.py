from typing import Final
import turtle
import time
import random


WIDTH: Final = 500
HEIGHT: Final = 500
COLORS: Final = {
    "seagreen": "Морской зеленый", 
    "darkcyan": "Глубокий сине-зелёный", 
    "lightseagreen": "Светло-морской зеленый", 
    "deepskyblue": "Глубокий небесно-голубой", 
    "royalblue": "Королевский синий",
    "blue": "Синий", 
    "mediumblue": "Умеренный синий", 
    "darkblue": "Тёмно-синий",
    "slateblue": "Аспидно-синий", 
    "blueviolet": "Сине-фиолетовый"
    }


def get_number_of_racers():
    racers = input("Введите кол-во черепах для гонки (от 2 до 10): ")
    while not racers.isdigit() or not 2 <= int(racers) <= 10:
        print("Введено некорректное число.")
        racers = input("Введите кол-во черепах для гонки (от 2 до 10): ")
    return int(racers)
    

def init_turtle(coords, name):
    screen = turtle.Screen()
    screen.setup(*coords)
    screen.title(name)
    time.sleep(5)


def create_turtles(colors):
    turtles = []
    spacing = WIDTH // (len(colors) + 1)
    for color_number, color in enumerate(colors):
        current_turtle = turtle.Turtle()
        current_turtle.shape("turtle")
        current_turtle.color(color)
        current_turtle.left(90)
        current_turtle.penup()
        current_turtle.setpos(-WIDTH // 2 + (color_number + 1) * spacing, -HEIGHT // 2 + 20)
        current_turtle.pendown()
        turtles.append((current_turtle, color))
    return turtles


def race(colors):
    turtles = create_turtles(colors)
    while True:
        for current_turtle in turtles:
            distance = random.randint(1, 20)
            current_turtle[0].fd(distance)
            x, y = current_turtle[0].pos()
            if y >= HEIGHT // 2 -10:
                return COLORS[current_turtle[1]]


def main():
    number_of_racers = get_number_of_racers()
    init_turtle((WIDTH, HEIGHT), "turtle window")
    eng_colors = list(COLORS.keys())
    random.shuffle(eng_colors)
    print(f"{race(eng_colors[0:number_of_racers])} победил!!!")
    time.sleep(5)


if __name__ == "__main__":
    main()
