
from turtle import Turtle

class Snake:
    starting_position = [(0, 0), (-20, 0), (-40, 0)]

    def __init__(self):
        self.pieces = []
        self.create_snake()

    def create_snake(self):
        for position in self.starting_position:
            new_piece = Turtle("square")
            new_piece.color("white")
            new_piece.penup()
            new_piece.goto(position)
            self.pieces.append(new_piece)
