import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

player = Player()
cars = CarManager()
sb = Scoreboard()

screen.listen()
screen.onkey(player.move_forward, "Up")
screen.onkey(player.move_left, "Left")
screen.onkey(player.move_right, "Right")
screen.onkey(player.move_down, "Down")
player.goto(0, -290)

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    cars.create_car()
    cars.move_cars()

   
    for car in cars.all_cars:
        if car.distance(player) < 20:
            game_is_on = False
            sb.game_is_over()

    
    if player.is_at_finish_line():
        player.go_to_start()
        cars.level_up()
        sb.point()

screen.exitonclick()
