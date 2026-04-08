import pygame as pg

from pygame.image import load
from pygame.transform import scale_by
from random import uniform

from classes.units.base.class_BadUnit import BadUnit

class YandexIcon(BadUnit):
    def __init__(self, screen, step, fail_speed=30):
        super().__init__(screen, step, fail_speed)
        self.name = 'YandexIcon'

        self.image = scale_by(load('images/Yandex.svg').convert_alpha(), 0.5)
        self.generator()