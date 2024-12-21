from dataclasses import dataclass
from random import randint
from time import time as timer

import pygame as pg

from config import config
from players import Player
from enemies import Enemy, Asteroid


@dataclass
class GameState:
    def __init__(self):
        self._base_init()
        self._init_player()
        self._init_monsters()
        self._init_asteroids()
        self._init_music()

    def _base_init(self):
        self.window = pg.display.set_mode((config.WINDOW_WIDTH, config.WINDOW_HEIGHT))
        pg.display.set_caption(config.WINDOW_TITLE)
        self.background = pg.transform.scale(pg.image.load(config.BACKGROUND_IMG),
                                             (config.WINDOW_WIDTH, config.WINDOW_HEIGHT))

        self.lost = 0
        self.score = 0
        self.life = config.LIFE

        pg.font.init()
        self.font1 = pg.font.SysFont(config.MAIN_FONT, config.MAIN_FONT_SIZE)
        self.font2 = pg.font.SysFont(config.MAIN_FONT, config.MAIN_FONT_SIZE)
        self.win = self.font1.render(config.WIN_CAPTION, True, config.WIN_BG_COLOR)
        self.lose = self.font1.render(config.LOSE_CAPTION, True, config.LOSE_BG_COLOR)

        self.bullets = pg.sprite.Group()

        self.game = True
        self.finish = False
        self.num_fire = 0
        self.rel_time = False

        self.last_time = None

    def _init_player(self):
        self.player = Player(
            self,
            config.PLAYER_IMG,
            5,
            config.WINDOW_HEIGHT - config.PLAYER_IMG_HEIGHT,
            config.PLAYER_IMG_WIDTH,
            config.PLAYER_IMG_HEIGHT,
            4
        )

    def _init_monsters(self):
        self.monsters = pg.sprite.Group()
        for _ in range(config.MONSTER_NUM):
            self.monsters.add(
                Enemy(
                    self,
                    config.MONSTER_IMG,
                    randint(5, config.WINDOW_WIDTH - 5),
                    0,
                    config.MONSTER_IMG_WIDTH,
                    config.MONSTER_IMG_HEIGHT,
                    randint(config.MONSTER_SPEED_MIN, config.MONSTER_SPEED_MAX)
                )
            )

    def _init_asteroids(self):
        self.asteroids = pg.sprite.Group()
        for _ in range(config.ASTEROID_NUM):
            self.asteroids.add(
                Asteroid(
                    self,
                    config.ASTEROID_IMG,
                    randint(5, config.WINDOW_WIDTH - 5),
                    0,
                    config.ASTEROID_IMG_WIDTH,
                    config.ASTEROID_IMG_HEIGHT,
                    randint(config.ASTEROID_SPEED_MIN, config.ASTEROID_SPEED_MAX)
                )
            )

    def _init_music(self):
        pg.mixer.init()
        pg.mixer.music.load(config.SPACE_SOUND)
        pg.mixer.music.play()
        self.fire_sound = pg.mixer.Sound(config.FIRE_SOUND)


class GameProcessor:
    def __init__(self):
        self.game_state = GameState()

    def _handle_event(self, event: pg.event.Event):
        if event.type == pg.QUIT:
            self.game_state.game = False
        elif event.type == pg.KEYDOWN:
            if event.key == pg.K_SPACE:
                if self.game_state.num_fire < config.CAGE_SIZE and not self.game_state.rel_time:
                    self.game_state.fire_sound.play()
                    self.game_state.player.fire()
                    self.game_state.num_fire += 1
                if self.game_state.num_fire >= config.CAGE_SIZE and not self.game_state.rel_time:
                    self.game_state.rel_time = True
                    self.game_state.last_time = timer()

    def _update_sprites(self):
        self.game_state.window.blit(self.game_state.background, (0, 0))

        self.game_state.player.reset()
        self.game_state.player.update()

        self.game_state.monsters.draw(self.game_state.window)
        self.game_state.monsters.update()

        self.game_state.bullets.draw(self.game_state.window)
        self.game_state.bullets.update()

        self.game_state.asteroids.draw(self.game_state.window)
        self.game_state.asteroids.update()

    def _recharge(self):
        now_time = timer()

        if now_time - self.game_state.last_time < config.RECHARGE_TIME:
            reload = self.game_state.font2.render(config.RELOAD_CAPTION, 1, config.RELOAD_BG_COLOR)
            self.game_state.window.blit(reload, config.RELOAD_POSITION)
        else:
            self.game_state.num_fire = 0
            self.game_state.rel_time = False

    def _check_collides(self):
        collides = pg.sprite.groupcollide(self.game_state.monsters, self.game_state.bullets, True, True)
        for _ in collides:
            self.game_state.score += 1
            monster = Enemy(self.game_state, config.MONSTER_IMG,
                            randint(config.MONSTER_IMG_WIDTH, config.WINDOW_WIDTH - config.MONSTER_IMG_WIDTH),
                            -40, config.MONSTER_IMG_WIDTH, config.MONSTER_IMG_HEIGHT,
                            randint(config.MONSTER_SPEED_MIN, config.MONSTER_SPEED_MAX))
            self.game_state.monsters.add(monster)

        collides2 = pg.sprite.spritecollide(self.game_state.player, self.game_state.monsters, False)
        for _ in collides2:
            monster = Enemy(self.game_state, config.MONSTER_IMG,
                            randint(config.MONSTER_IMG_WIDTH, config.WINDOW_WIDTH - config.MONSTER_IMG_WIDTH),
                            -40, config.MONSTER_IMG_WIDTH, config.MONSTER_IMG_HEIGHT,
                            randint(config.MONSTER_SPEED_MIN, config.MONSTER_SPEED_MAX))
            self.game_state.monsters.add(monster)

        collides3 = pg.sprite.spritecollide(self.game_state.player, self.game_state.asteroids, False)
        for _ in collides3:
            astro = Asteroid(self.game_state, config.ASTEROID_IMG,
                             randint(config.ASTEROID_IMG_WIDTH, config.WINDOW_WIDTH - config.ASTEROID_IMG_WIDTH), -40,
                             config.ASTEROID_IMG_WIDTH, config.ASTEROID_IMG_HEIGHT,
                             randint(config.ASTEROID_SPEED_MIN, config.ASTEROID_SPEED_MAX))
            self.game_state.asteroids.add(astro)

        if pg.sprite.spritecollide(self.game_state.player, self.game_state.monsters, False) or pg.sprite.spritecollide(
                self.game_state.player, self.game_state.asteroids, False):
            pg.sprite.spritecollide(self.game_state.player, self.game_state.monsters, True)
            pg.sprite.spritecollide(self.game_state.player, self.game_state.asteroids, True)
            self.game_state.life -= 1

    def _render_game_result(self):
        if self.game_state.life == 0 or self.game_state.lost > config.MAX_LOST:
            self.game_state.finish = True
            self.game_state.window.blit(self.game_state.lose, config.LOSE_POSITION)

        if self.game_state.score >= config.GOAL:
            self.game_state.finish = True
            self.game_state.window.blit(self.game_state.win, config.WIN_POSITION)

    def _render_captions(self):
        text = self.game_state.font2.render(config.SCORE_CAPTION.format(score=self.game_state.score), 1,
                                            config.SCORE_BG_COLOR)
        self.game_state.window.blit(text, config.SCORE_POSITION)

        text_lose = self.game_state.font2.render(config.LOST_BULLETS_CAPTION.format(lost_bullets=self.game_state.lost),
                                                 1, config.LOST_BULLETS_BG_COLOR)
        self.game_state.window.blit(text_lose, config.LOST_BULLETS_POSITION)

        text_life = self.game_state.font1.render(config.LIFE_CAPTION.format(life=self.game_state.life), 1,
                                                 config.LIFE_BG_COLOR)
        self.game_state.window.blit(text_life, config.LIFE_POSITION)

    def _main_logic(self):
        self._update_sprites()

        if self.game_state.rel_time:
            self._recharge()

        self._check_collides()
        self._render_game_result()
        pg.display.update()

    def run(self):
        while self.game_state.game:
            for e in pg.event.get():
                self._handle_event(e)

            if not self.game_state.finish:
                self._main_logic()

            pg.time.delay(50)


if __name__ == '__main__':
    GameProcessor().run()
