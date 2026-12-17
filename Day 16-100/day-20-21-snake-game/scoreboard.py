from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Courier", 24, "normal")
BOARD_POS = (0, 265)

class ScoreBoard(Turtle):

    def __init__(self):
        super().__init__()
        self.penup()
        self.color("yellow")
        self.hideturtle()
        self.goto(BOARD_POS)
        self.score = 0
        self.show_score()

    def show_score(self):
        self.write(f"Score: {self.score}", align=ALIGNMENT, font=FONT)

    def increase_score(self):
        self.score += 1
        self.clear()
        self.show_score()

    def game_over(self):
        self.goto(0, 0)
        self.color("white")
        self.write("GAME OVER",align=ALIGNMENT, font=FONT)