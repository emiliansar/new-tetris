import pygame as pg

class BtnReset:
    def __init__(self, screen):
        self.scr = screen
        self.rect = pg.Rect(
            self.scr.get_width() // 2 - 150,
            self.scr.get_height()// 2 + 100,
            300,
            100
        )
        self.text = "Играть заново"
        self.color = "#fff"
        self.current_back = "#1e1e1e"
        # rgb(200, 200, 200)
        self.font = pg.font.Font(None, 36)

    def is_clicked(self, mouse_pos, mouse_click):
        if self.rect.collidepoint(mouse_pos) and mouse_click:
            return True
        return False

    def update(self):
        pg.draw.rect(self.scr, self.current_back, self.rect, border_radius=12)
        pg.draw.rect(self.scr, (200, 200, 200), self.rect, 2, border_radius=12)

        text_surf = self.font.render(self.text, True, (255, 255, 255))
        rect_surf = text_surf.get_rect(center=(self.rect.center))
        self.scr.blit(text_surf, rect_surf)