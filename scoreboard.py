from turtle import Turtle


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()

        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto(-370, 310)

    def update_scoreboard(self, score, lives, round_number, high_score):
        self.clear()
        self.goto(-370, 310)
        self.write(
            f"Score: {score}   High Score: {high_score}   Lives: {lives}   Round: {round_number}",
            font=("Arial", 16, "normal")
        )

    def show_message(self, text):
        self.goto(0, 0)
        self.color("red")
        self.write(
            text,
            align="center",
            font=("Arial", 36, "bold")
        )