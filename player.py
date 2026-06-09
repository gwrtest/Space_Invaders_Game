from turtle import Turtle


class Player(Turtle):
    def __init__(self):
        super().__init__()

        self.shape("triangle")
        self.color("cyan")
        self.penup()
        self.setheading(90)

        self.move_speed = 25
        self.starting_position = (0, -280)

        self.goto(self.starting_position)

    def move_left(self):
        new_x = self.xcor() - self.move_speed

        if new_x < -360:
            new_x = -360

        self.setx(new_x)

    def move_right(self):
        new_x = self.xcor() + self.move_speed

        if new_x > 360:
            new_x = 360

        self.setx(new_x)

    def reset_position(self):
        self.goto(self.starting_position)