from turtle import Turtle


class AlienManager:
    def __init__(self):
        self.aliens = []
        self.direction = 1
        self.move_speed = 8
        self.drop_distance = 30

        self.create_aliens()

    def create_aliens(self):
        start_x = -270
        start_y = 220

        for row in range(4):
            for col in range(8):
                alien = Turtle()
                alien.shape("turtle")
                alien.color("lime")
                alien.penup()
                alien.setheading(270)
                alien.goto(start_x + col * 75, start_y - row * 55)

                self.aliens.append(alien)

    def move_aliens(self):
        hit_edge = False

        for alien in self.aliens:
            new_x = alien.xcor() + self.move_speed * self.direction
            alien.setx(new_x)

            if alien.xcor() > 360 or alien.xcor() < -360:
                hit_edge = True

        if hit_edge:
            self.direction *= -1

            for alien in self.aliens:
                alien.sety(alien.ycor() - self.drop_distance)

    def remove_alien(self, alien):
        alien.hideturtle()
        self.aliens.remove(alien)

    def get_lowest_aliens(self):
        lowest_aliens = {}

        for alien in self.aliens:
            column_x = round(alien.xcor())

            if column_x not in lowest_aliens:
                lowest_aliens[column_x] = alien
            else:
                if alien.ycor() < lowest_aliens[column_x].ycor():
                    lowest_aliens[column_x] = alien

        return list(lowest_aliens.values())