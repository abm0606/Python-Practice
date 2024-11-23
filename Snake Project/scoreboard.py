from turtle import Turtle

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        try:
            with open("snake_data.txt", mode="r") as highscore_data:
                highscore_str = highscore_data.read().strip()
                self.highscore = int(highscore_str)
        except FileNotFoundError:
            self.highscore = 0
        except ValueError:
            print("The highscore data is corrupted. Resetting to 0.")
            self.highscore = 0
        self.color("yellow")
        self.penup()
        self.hideturtle()
        self.goto(0, 280)
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.score} High Score: {self.highscore}", align="center", font=("Arial", 12, "normal"))

    def increase_score(self):
        self.score += 1
        self.update_scoreboard()

    def reset(self):
        if self.score > self.highscore:
            self.highscore = self.score
            with open("snake_data.txt", mode="w") as highscore_data:
                highscore_data.write(f"{self.highscore}")
        self.score = 0
        self.update_scoreboard()

    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER", align="center", font=("Arial", 12, "normal"))
