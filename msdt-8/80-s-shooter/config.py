from dataclasses import dataclass


@dataclass
class Config:
    WINDOW_TITLE: str = "Шутер"
    WINDOW_WIDTH: int = 700
    WINDOW_HEIGHT: int = 500
    BACKGROUND_IMG: str = "assets/images/galaxy.jpg"

    MAIN_FONT: str = "Arial"
    MAIN_FONT_SIZE: int = 36

    WIN_CAPTION: str = "YOU WIN"
    WIN_BG_COLOR: tuple[int, int, int] = (255, 255, 255)
    WIN_POSITION: tuple[int, int] = (200, 200)

    LOSE_CAPTION: str = "YOU LOSE"
    LOSE_BG_COLOR: tuple[int, int, int] = (180, 0, 0)
    LOSE_POSITION: tuple[int, int] = (200, 200)

    RELOAD_CAPTION: str = "Wait, reload..."
    RELOAD_BG_COLOR: tuple[int, int, int] = (150, 0, 0)
    RELOAD_POSITION: tuple[int, int] = (260, 460)

    SCORE_CAPTION: str = "Счет: {score}"
    SCORE_BG_COLOR: tuple[int, int, int] = (255, 255, 255)
    SCORE_POSITION: tuple[int, int] = (10, 20)

    LOST_BULLETS_CAPTION: str = "Пропущено: {lost_bullets}"
    LOST_BULLETS_BG_COLOR: tuple[int, int, int] = (255, 255, 255)
    LOST_BULLETS_POSITION: tuple[int, int] = (10, 50)

    LIFE_CAPTION: str = "{life}"
    LIFE_BG_COLOR: tuple[int, int, int] = (0, 150, 0)
    LIFE_POSITION: tuple[int, int] = (650, 10)

    PLAYER_IMG: str = "assets/images/rocket.png"
    PLAYER_IMG_WIDTH: int = 80
    PLAYER_IMG_HEIGHT: int = 100
    SPEED: int = 4

    MONSTER_IMG: str = "assets/images/ufo2.png"
    MONSTER_IMG_WIDTH: int = 80
    MONSTER_IMG_HEIGHT: int = 50
    MONSTER_SPEED_MIN: int = 2
    MONSTER_SPEED_MAX: int = 5
    MONSTER_NUM: int = 5

    ASTEROID_IMG: str = "assets/images/asteroid.png"
    ASTEROID_IMG_WIDTH: int = 80
    ASTEROID_IMG_HEIGHT: int = 50
    ASTEROID_SPEED_MIN: int = 2
    ASTEROID_SPEED_MAX: int = 5
    ASTEROID_NUM: int = 3

    SPACE_SOUND: str = "assets/music/space.ogg"
    FIRE_SOUND: str = "assets/music/fire.ogg"
    BULLET_IMG: str = "assets/images/bullet.png"

    MAX_LOST: int = 10
    GOAL: int = 10
    LIFE: int = 3
    CAGE_SIZE: int = 5
    RECHARGE_TIME: float = 3.


config = Config()
