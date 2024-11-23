FONT = ("Courier", 24, "normal")

from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()  
        self.color("black")
        self.penup()
        self.hideturtle()
        self.score = 0
        self.update_sb()

    def update_sb(self):
        self.clear()
        self.goto(0, 270)
        self.write(self.score, align="center", font=FONT)

    def point(self):
        self.score += 1
        self.update_sb()   
    
    def game_is_over(self):
        self.clear()
        self.goto(0, 0)
        self.write("Game Over", align="center", font=FONT)
