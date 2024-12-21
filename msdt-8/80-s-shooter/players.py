import pygame as pg

from config import config
from sprite import GameSprite


class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()


class Player(GameSprite):
    def update(self):
        keys_pressed = pg.key.get_pressed()
        if keys_pressed[pg.K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys_pressed[pg.K_RIGHT] and self.rect.x < config.WINDOW_WIDTH - config.PLAYER_IMG_WIDTH:
            self.rect.x += self.speed

    def fire(self):
        bullet = Bullet(self.game_state, config.BULLET_IMG, self.rect.centerx, self.rect.top, 15, 20, -15)
        self.game_state.bullets.add(bullet)
