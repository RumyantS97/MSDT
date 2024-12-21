from typing import TYPE_CHECKING

import pygame as pg

if TYPE_CHECKING:
    from Shooter import GameState


class GameSprite(pg.sprite.Sprite):
    def __init__(self, game_state: 'GameState', player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__()
        self.game_state = game_state
        self.image = pg.transform.scale(pg.image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        self.game_state.window.blit(self.image, (self.rect.x, self.rect.y))
