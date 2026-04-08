import pygame as pg

class Victory:
    def __init__(self, screen):
        self.scr = screen
        self.font = pg.font.Font(None, 64)
        self.text = self.font.render("ПОБЕДА!", True, (0, 180, 0))
        self.rect = self.text.get_rect(center=(
            self.scr.get_width() // 2,
            self.scr.get_height() // 2 - 30
        ))
        
        self.sub_font = pg.font.Font(None, 36)
        self.sub_text = self.sub_font.render("Вы удалили все вирусы!", True, (0, 0, 0))
        self.sub_rect = self.sub_text.get_rect(center=(
            self.scr.get_width() // 2,
            self.scr.get_height() // 2 + 30
        ))
        
        self.hint_font = pg.font.Font(None, 28)
        self.hint_text = self.hint_font.render("Нажмите R чтобы начать заново", True, (100, 100, 100))
        self.hint_rect = self.hint_text.get_rect(center=(
            self.scr.get_width() // 2,
            self.scr.get_height() // 2 + 80
        ))

    def update(self):
        self.scr.blit(self.text, self.rect)
        self.scr.blit(self.sub_text, self.sub_rect)
        self.scr.blit(self.hint_text, self.hint_rect)