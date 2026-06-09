from turtle import Turtle


class AlienBomb(Turtle):
    def __init__(self):
        super().__init__()

        self.shape("circle")
        self.color("red")
        self.penup()
        self.shapesize(stretch_wid=0.4, stretch_len=0.4)

        self.speed = 3
        self.active = False

        self.hideturtle()

    def drop(self, alien_x, alien_y):
        if not self.active:
            self.active = True
            self.goto(alien_x, alien_y - 20)
            self.showturtle()

    def move(self):
        if self.active:
            self.sety(self.ycor() - self.speed)

            if self.ycor() < -340:
                self.reset()

    def reset(self):
        self.active = False
        self.hideturtle()