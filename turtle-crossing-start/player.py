STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280

from turtle import Turtle


class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.color("black")
        self.penup()
    
    def move_forward(self):
        self.goto(self.xcor(), self.ycor() + 20)

    def move_left(self):
        self.goto(self.xcor() - 20, self.ycor() + 20)
    
    def move_right(self):
        self.goto(self.xcor() + 20, self.ycor() + 20)
    
    def move_down(self):
        self.goto(self.xcor(), self.ycor() - 20)

    def go_to_start(self):
        self.goto(0, -280)

    def is_at_finish_line(self):
        return self.ycor() > 280