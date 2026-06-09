import turtle
import time
import random

from player import Player
from bullet import Bullet
from alien import AlienManager
from alien_bomb import AlienBomb
from barrier import BarrierManager
from scoreboard import Scoreboard
from highscore import HighScoreManager


class Game:
    def __init__(self):
        self.screen = turtle.Screen()
        self.screen.title("Space Invaders - OOP")
        self.screen.bgcolor("black")
        self.screen.setup(width=800, height=700)
        self.screen.tracer(0)

        self.player = Player()
        self.bullet = Bullet()
        self.alien_manager = AlienManager()
        self.barrier_manager = BarrierManager()
        self.scoreboard = Scoreboard()
        self.highscore_manager = HighScoreManager()

        self.score = 0
        self.lives = 3
        self.round_number = 1
        self.game_over = False

        self.last_alien_move = time.time()
        self.last_bomb_drop = time.time()

        self.alien_move_delay = 0.45
        self.bomb_drop_delay = 1.5

        self.bombs = []

        for _ in range(5):
            self.bombs.append(AlienBomb())

        self.setup_controls()
        self.scoreboard.update_scoreboard(
            self.score,
            self.lives,
            self.round_number,
            self.highscore_manager.high_score
        )

    def setup_controls(self):
        self.screen.listen()
        self.screen.onkeypress(self.player.move_left, "Left")
        self.screen.onkeypress(self.player.move_right, "Right")
        self.screen.onkeypress(self.fire_bullet, "space")

    def fire_bullet(self):
        if not self.game_over:
            self.bullet.fire(self.player.xcor(), self.player.ycor())

    def start_new_round(self):
        self.round_number += 1

        self.player.reset_position()
        self.bullet.reset()

        for bomb in self.bombs:
            bomb.reset()

        self.alien_manager.create_aliens()

        self.alien_move_delay *= 0.85
        self.bomb_drop_delay *= 0.97

        if self.alien_move_delay < 0.12:
            self.alien_move_delay = 0.12

        if self.bomb_drop_delay < 0.8:
            self.bomb_drop_delay = 0.8

        if self.round_number in [3, 5, 8]:
            self.bombs.append(AlienBomb())

        self.scoreboard.update_scoreboard(
            self.score,
            self.lives,
            self.round_number,
            self.highscore_manager.high_score
        )

    def drop_bomb(self):
        if len(self.alien_manager.aliens) == 0:
            return

        max_bombs = min(2 + self.round_number // 3, 5)
        active_bombs = sum(1 for bomb in self.bombs if bomb.active)

        if active_bombs >= max_bombs:
            return

        available_bombs = [bomb for bomb in self.bombs if not bomb.active]

        if not available_bombs:
            return

        shooting_aliens = self.alien_manager.get_lowest_aliens()

        if not shooting_aliens:
            return

        bomb = random.choice(available_bombs)
        alien = random.choice(shooting_aliens)

        bomb.drop(alien.xcor(), alien.ycor())

    def check_bullet_alien_collision(self):
        if not self.bullet.active:
            return

        for alien in self.alien_manager.aliens[:]:
            if self.bullet.distance(alien) < 25:
                self.score += 10

                self.scoreboard.update_scoreboard(
                    self.score,
                    self.lives,
                    self.round_number,
                    self.highscore_manager.high_score
                )

                self.bullet.reset()
                self.alien_manager.remove_alien(alien)
                break

    def check_bullet_barrier_collision(self):
        if not self.bullet.active:
            return

        for block in self.barrier_manager.blocks[:]:
            if self.bullet.distance(block) < 22:
                self.bullet.reset()
                self.barrier_manager.remove_block(block)
                break

    def check_bomb_barrier_collision(self):
        for bomb in self.bombs:
            if not bomb.active:
                continue

            for block in self.barrier_manager.blocks[:]:
                if bomb.distance(block) < 22:
                    bomb.reset()
                    self.barrier_manager.remove_block(block)
                    break

    def check_bomb_player_collision(self):
        for bomb in self.bombs:
            if bomb.active and bomb.distance(self.player) < 30:
                self.lives -= 1

                self.scoreboard.update_scoreboard(
                    self.score,
                    self.lives,
                    self.round_number,
                    self.highscore_manager.high_score
                )

                bomb.reset()
                self.player.reset_position()
                self.bullet.reset()

                if self.lives <= 0:
                    self.end_game("GAME OVER")

                break

    def check_alien_barrier_collision(self):
        for alien in self.alien_manager.aliens[:]:
            for block in self.barrier_manager.blocks[:]:
                if alien.distance(block) < 25:
                    self.barrier_manager.remove_block(block)
                    break

    def check_alien_player_collision(self):
        for alien in self.alien_manager.aliens:
            if alien.distance(self.player) < 35 or alien.ycor() < self.player.ycor() + 40:
                self.lives -= 1

                self.scoreboard.update_scoreboard(
                    self.score,
                    self.lives,
                    self.round_number,
                    self.highscore_manager.high_score
                )

                if self.lives <= 0:
                    self.end_game("GAME OVER")
                else:
                    self.player.reset_position()
                    self.bullet.reset()

                    for bomb in self.bombs:
                        bomb.reset()

                break

    def check_round_complete(self):
        if len(self.alien_manager.aliens) == 0:
            self.start_new_round()

    def end_game(self, text):
        self.game_over = True
        self.bullet.reset()

        for bomb in self.bombs:
            bomb.reset()

        self.highscore_manager.save_high_score(self.score)

        self.scoreboard.update_scoreboard(
            self.score,
            self.lives,
            self.round_number,
            self.highscore_manager.high_score
        )

        self.scoreboard.show_message(text)

    def run(self):
        while True:
            self.screen.update()

            if not self.game_over:
                self.bullet.move()

                for bomb in self.bombs:
                    bomb.move()

                if time.time() - self.last_alien_move > self.alien_move_delay:
                    self.alien_manager.move_aliens()
                    self.last_alien_move = time.time()

                if time.time() - self.last_bomb_drop > self.bomb_drop_delay:
                    self.drop_bomb()
                    self.last_bomb_drop = time.time()

                self.check_bullet_alien_collision()
                self.check_bullet_barrier_collision()
                self.check_bomb_barrier_collision()
                self.check_bomb_player_collision()
                self.check_alien_barrier_collision()
                self.check_alien_player_collision()
                self.check_round_complete()

            time.sleep(0.01)