from random import randint
from time import time as timer

import pygame as pg

from config import config


class GameSprite(pg.sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__()
        self.image = pg.transform.scale(pg.image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Player(GameSprite):
    def update(self):
        keys_pressed = pg.key.get_pressed()
        if keys_pressed[pg.K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys_pressed[pg.K_RIGHT] and self.rect.x < win_width - config.PLAYER_IMG_WIDTH:
            self.rect.x += self.speed

    def fire(self):
        bullet = Bullet(config.BULLET_IMG, self.rect.centerx, self.rect.top, 15, 20, -15)
        bullets.add(bullet)


class Enemy(GameSprite):
    def update(self):
        global lost
        if self.rect.y <= win_height:
            self.rect.y += self.speed
        else:
            self.rect.y = 0
            self.rect.x = randint(config.MONSTER_IMG_WIDTH, win_width - config.MONSTER_IMG_WIDTH)
            lost = lost + 1


class Asteroid(GameSprite):
    def update(self):
        global lost
        if self.rect.y <= win_height:
            self.rect.y += self.speed
        else:
            self.rect.y = 0
            self.rect.x = randint(config.ASTEROID_IMG_WIDTH, win_width - config.ASTEROID_IMG_WIDTH)


class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()


win_height = config.WINDOW_HEIGHT
win_width = config.WINDOW_WIDTH
window = pg.display.set_mode((win_width, win_height))
pg.display.set_caption(config.WINDOW_TITLE)
background = pg.transform.scale(pg.image.load(config.BACKGROUND_IMG), (config.WINDOW_WIDTH, config.WINDOW_HEIGHT))

lost = 0
score = 0
goal = 10
life = config.LIFE

pg.font.init()
font1 = pg.font.SysFont(config.MAIN_FONT, config.MAIN_FONT_SIZE)
font2 = pg.font.SysFont(config.MAIN_FONT, config.MAIN_FONT_SIZE)
win = font1.render(config.WIN_CAPTION, True, config.WIN_BG_COLOR)
lose = font1.render(config.LOSE_CAPTION, True, config.LOSE_BG_COLOR)

player = Player(config.PLAYER_IMG, 5, win_height - config.PLAYER_IMG_WIDTH, config.PLAYER_IMG_WIDTH, config.PLAYER_IMG_HEIGHT, 4)
monster1 = Enemy(config.MONSTER_IMG, randint(5, win_width - 5), 0, config.MONSTER_IMG_WIDTH, config.MONSTER_IMG_HEIGHT, randint(config.MONSTER_SPEED_MIN, config.MONSTER_SPEED_MAX))
monster2 = Enemy(config.MONSTER_IMG, randint(5, win_width - 5), 0, config.MONSTER_IMG_WIDTH, config.MONSTER_IMG_HEIGHT, randint(config.MONSTER_SPEED_MIN, config.MONSTER_SPEED_MAX))
monster3 = Enemy(config.MONSTER_IMG, randint(5, win_width - 5), 0, config.MONSTER_IMG_WIDTH, config.MONSTER_IMG_HEIGHT, randint(config.MONSTER_SPEED_MIN, config.MONSTER_SPEED_MAX))
monster4 = Enemy(config.MONSTER_IMG, randint(5, win_width - 5), 0, config.MONSTER_IMG_WIDTH, config.MONSTER_IMG_HEIGHT, randint(config.MONSTER_SPEED_MIN, config.MONSTER_SPEED_MAX))
monster5 = Enemy(config.MONSTER_IMG, randint(5, win_width - 5), 0, config.MONSTER_IMG_WIDTH, config.MONSTER_IMG_HEIGHT, randint(config.MONSTER_SPEED_MIN, config.MONSTER_SPEED_MAX))

astro1 = Asteroid(config.ASTEROID_IMG, randint(5, win_width - 5), 0, config.ASTEROID_IMG_WIDTH, config.ASTEROID_IMG_HEIGHT, randint(config.ASTEROID_SPEED_MIN, config.ASTEROID_SPEED_MAX))
astro2 = Asteroid(config.ASTEROID_IMG, randint(5, win_width - 5), 0, config.ASTEROID_IMG_WIDTH, config.ASTEROID_IMG_HEIGHT, randint(config.ASTEROID_SPEED_MIN, config.ASTEROID_SPEED_MAX))
astro3 = Asteroid(config.ASTEROID_IMG, randint(5, win_width - 5), 0, config.ASTEROID_IMG_WIDTH, config.ASTEROID_IMG_HEIGHT, randint(config.ASTEROID_SPEED_MIN, config.ASTEROID_SPEED_MAX))

monsters = pg.sprite.Group()
monsters.add(monster1)
monsters.add(monster2)
monsters.add(monster3)
monsters.add(monster4)
monsters.add(monster5)

asteroids = pg.sprite.Group()
asteroids.add(astro1)
asteroids.add(astro2)
asteroids.add(astro3)

bullets = pg.sprite.Group()

pg.mixer.init()
pg.mixer.music.load(config.SPACE_SOUND)
pg.mixer.music.play()
fire_sound = pg.mixer.Sound(config.FIRE_SOUND)

game = True
finish = False

num_fire = 0
rel_time = False

while game:
    for e in pg.event.get():
        if e.type == pg.QUIT:
            game = False
        elif e.type == pg.KEYDOWN:
            if e.key == pg.K_SPACE:
                if num_fire < config.CAGE_SIZE and rel_time == False:
                    fire_sound.play()
                    player.fire()
                    num_fire = num_fire + 1
                if num_fire >= config.CAGE_SIZE and rel_time == False:
                    rel_time = True
                    last_time = timer()

    if finish != True:
        window.blit(background, (0, 0))

        player.reset()
        player.update()

        monsters.draw(window)
        monsters.update()

        bullets.draw(window)
        bullets.update()

        asteroids.draw(window)
        asteroids.update()

        if rel_time == True:
            now_time = timer()

            if now_time - last_time < 3:
                reload = font2.render(config.RELOAD_CAPTION, 1, config.RELOAD_BG_COLOR)
                window.blit(reload, config.RELOAD_POSITION)
            else:
                num_fire = 0
                rel_time = False

        collides = pg.sprite.groupcollide(monsters, bullets, True, True)
        for c in collides:
            score = score + 1
            monster = Enemy(config.MONSTER_IMG, randint(config.MONSTER_IMG_WIDTH, win_width - config.MONSTER_IMG_WIDTH), -40, config.MONSTER_IMG_WIDTH, config.MONSTER_IMG_HEIGHT, randint(config.MONSTER_SPEED_MIN, config.MONSTER_SPEED_MAX))
            monsters.add(monster)

        collides2 = pg.sprite.spritecollide(player, monsters, False)
        for c in collides2:
            monster = Enemy(config.MONSTER_IMG, randint(config.MONSTER_IMG_WIDTH, win_width - config.MONSTER_IMG_WIDTH), -40, config.MONSTER_IMG_WIDTH, config.MONSTER_IMG_HEIGHT, randint(config.MONSTER_SPEED_MIN, config.MONSTER_SPEED_MAX))
            monsters.add(monster)

        collides3 = pg.sprite.spritecollide(player, asteroids, False)
        for c in collides3:
            astro = Asteroid(config.ASTEROID_IMG, randint(config.ASTEROID_IMG_WIDTH, win_width - config.ASTEROID_IMG_WIDTH), -40, config.ASTEROID_IMG_WIDTH, config.ASTEROID_IMG_HEIGHT, randint(config.ASTEROID_SPEED_MIN, config.ASTEROID_SPEED_MAX))
            asteroids.add(astro)

        if pg.sprite.spritecollide(player, monsters, False) or pg.sprite.spritecollide(player, asteroids, False):
            pg.sprite.spritecollide(player, monsters, True)
            pg.sprite.spritecollide(player, asteroids, True)
            life = life - 1

        if life == 0 or lost > config.MAX_LOST:
            finish = True
            window.blit(lose, config.LOSE_POSITION)

        if score >= goal:
            finish = True
            window.blit(win, config.WIN_POSITION)

        text = font2.render(config.SCORE_CAPTION.format(score=score), 1, config.SCORE_BG_COLOR)
        window.blit(text, config.SCORE_POSITION)

        text_lose = font2.render(config.LOST_BULLETS_CAPTION.format(lost_bullets=lost), 1, config.LOST_BULLETS_BG_COLOR)
        window.blit(text_lose, config.LOST_BULLETS_POSITION)

        text_life = font1.render(config.LIFE_CAPTION.format(life=life), 1, config.LIFE_BG_COLOR)
        window.blit(text_life, config.LIFE_POSITION)

        pg.display.update()

    pg.time.delay(50)
