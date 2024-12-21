from random import randint

from config import config
from sprite import GameSprite


class Enemy(GameSprite):
    def update(self):
        if self.rect.y <= config.WINDOW_HEIGHT:
            self.rect.y += self.speed
        else:
            self.rect.y = 0
            self.rect.x = randint(config.MONSTER_IMG_WIDTH, config.WINDOW_HEIGHT - config.MONSTER_IMG_WIDTH)
            self.game_state.lost += 1


class Asteroid(GameSprite):
    def update(self):
        if self.rect.y <= config.WINDOW_HEIGHT:
            self.rect.y += self.speed
        else:
            self.rect.y = 0
            self.rect.x = randint(config.ASTEROID_IMG_WIDTH, config.WINDOW_WIDTH - config.ASTEROID_IMG_WIDTH)
