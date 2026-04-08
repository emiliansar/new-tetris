import pygame as pg

from pygame.locals import QUIT, K_ESCAPE, KEYDOWN, RESIZABLE, FULLSCREEN, K_UP, K_LEFT, K_RIGHT, K_DOWN
from pygame.key import get_pressed

from pygame.image import load
from pygame.transform import scale_by
from random import choice

class Figure:
    def __init__(self, screen, step, grid, fail_speed=30):
        self.scr = screen
        self.cell_size = 128

        self.image = pg.Surface((self.cell_size, self.cell_size))
        self.image.fill((255, 0, 0))

        self.rect = self.image.get_rect()

        self.step = step
        self.fail_speed = fail_speed
        self.frame_counter = 0
        self.is_clicked = {
            'left': False,
            'right': False,
            'bottom': False,
        }

        self.generator()

    def generator(self):
        # self.rect = self.image.get_rect(center=(
        #     uniform((self.scr.get_width() - 128 * 8) // 2, (self.scr.get_width() - 128 * 8) // 2 + 128 * 8 - 128),
        #     0 + 128
        # ))

        # Центр поля (нужно передать от Battlefield)

        field_x = (self.scr.get_width() - 128 * 8) // 2
        field_width = 128 * 8

        # Случайная позиция внутри поля
        # poss_x = [field_x] + [field_x + (field_width * i) for i in range(1, 8)] + [field_x + field_width - self.rect.width]

        poss_x = [field_x + 128] + [field_x + (128 * i) for i in range(1, 8)]

        x = choice(poss_x)

        y = 128  # одна клетка сверху

        self.rect.center = (x, y)

    def move(self):
        self.frame_counter += 1

        if self.frame_counter % self.fail_speed == 0:
            self.rect.move_ip(0, self.step)

        keys = get_pressed()

        if keys[K_DOWN]:
            self.is_clicked['bottom'] = True
        if keys[K_LEFT]:
            self.is_clicked['left'] = True
        if keys[K_RIGHT]:
            self.is_clicked['right'] = True

        # Управление с задержкой
        if self.frame_counter % 5 == 0:
            if self.is_clicked['bottom']:
                self.rect.move_ip(0, self.step)
            if self.is_clicked['left']:
                self.rect.move_ip(-self.step, 0)
            if self.is_clicked['right']:
                self.rect.move_ip(self.step, 0)

            self.is_clicked = {
                'left': False,
                'right': False,
                'bottom': False,
            }

    def draw(self):
        self.scr.blit(self.image, self.rect)

    def update(self):
        self.move()
        self.scr.blit(self.image, self.rect)