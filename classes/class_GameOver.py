import pygame as pg

class GameOver:
    def __init__(self, screen):
        self.scr = screen
        self.font = pg.font.Font(None, 48)
        self.text = self.font.render("Игра окончена... Нажмите R чтобы начать заново", True, (0, 0, 0))
        self.rect = self.text.get_rect(center=(
            self.scr.get_width() // 2,
            self.scr.get_height() // 2
        ))
        self.sub_font = pg.font.Font(None, 24)
        self.sub_text = self.sub_font.render("Нажмите R чтобы начать заново", True, (0, 0, 0))
        self.sub_rect = self.sub_text.get_rect(center=(
            self.scr.get_width() // 2,
            self.scr.get_height() // 2 + 50
        ))

    def update(self):
        self.scr.blit(self.text, self.rect)
        self.scr.blit(self.sub_text, self.sub_rect)