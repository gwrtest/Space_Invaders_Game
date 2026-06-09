from turtle import Turtle


class Bullet(Turtle):
    def __init__(self):
        super().__init__()

        self.shape("square")
        self.color("yellow")
        self.penup()
        self.shapesize(stretch_wid=0.4, stretch_len=0.15)

        self.speed = 18
        self.active = False

        self.hideturtle()

    def fire(self, player_x, player_y):
        if not self.active:
            self.active = True
            self.goto(player_x, player_y + 25)
            self.showturtle()

    def move(self):
        if self.active:
            self.sety(self.ycor() + self.speed)

            if self.ycor() > 340:
                self.reset()

    def reset(self):
        self.active = False
        self.hideturtle()