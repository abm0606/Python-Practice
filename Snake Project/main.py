from turtle import Screen
import time
from snake import Snake  
from food import Food
from scoreboard import Scoreboard

screen = Screen()
screen.setup(600, 600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

snake = Snake()
food = Food()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()  

    # Detect collision with food
    if snake.pieces[0].distance(food) < 13:
        food.refreshing()
        snake.extend()
        scoreboard.increase_score()

   
    if snake.pieces[0].xcor() > 290 or snake.pieces[0].xcor() < -290 or snake.pieces[0].ycor() > 290 or snake.pieces[0].ycor() < -290:
       scoreboard.reset()
       snake.reset()

    for segment in snake.pieces[1:]:
        if snake.pieces[0].distance(segment) < 15:
            scoreboard.reset()
            snake.reset()

screen.exitonclick()
