import pygame as pg

class Abilities:
    def __init__(self, screen, field_x, field_y, field_width, field_height):
        self.scr = screen
        self.field_x = field_x
        self.field_y = field_y
        self.field_width = field_width
        self.field_height = field_height
        
        self.panel_x = field_x + field_width + 50
        self.panel_y = field_y
        self.panel_width = 250
        self.panel_height = 400
        
        self.mission_points = 0
        self.total_cleared = 0
        self.active_ability = None
        
        self.abilities = {
            'delete_1': {'name': 'Удалить 1', 'cost': 5, 'size': 1},
            'delete_9': {'name': 'Удалить 9', 'cost': 5, 'size': 3},
            'reset': {'name': 'Сброс', 'cost': 5, 'size': None},
        }
        
        self.font_title = pg.font.Font(None, 36)
        self.font_text = pg.font.Font(None, 28)

    def update_points(self, mission_points, total_cleared):
        self.mission_points = mission_points
        self.total_cleared = total_cleared

    def set_active_ability(self, ability_key):
        if ability_key in self.abilities:
            self.active_ability = ability_key

    def handle_click(self, pos):
        x, y = pos
        
        if not (self.panel_x <= x <= self.panel_x + self.panel_width and 
                self.panel_y <= y <= self.panel_y + self.panel_height):
            return None
        
        y_offset = self.panel_y + 180
        for key, ability in self.abilities.items():
            btn_rect = (self.panel_x + 20, y_offset, self.panel_width - 40, 60)
            if btn_rect[0] <= x <= btn_rect[0] + btn_rect[2] and btn_rect[1] <= y <= btn_rect[1] + btn_rect[3]:
                if self.mission_points >= ability['cost']:
                    self.active_ability = key
                    return key
            y_offset += 80
        
        return None

    def draw(self):
        pg.draw.rect(self.scr, (30, 30, 30), (self.panel_x, self.panel_y, self.panel_width, self.panel_height))
        pg.draw.rect(self.scr, (100, 100, 100), (self.panel_x, self.panel_y, self.panel_width, self.panel_height), 2)

        title = self.font_title.render("Очки миссии", True, (255, 255, 255))
        self.scr.blit(title, (self.panel_x + 20, self.panel_y + 20))

        points_text = self.font_title.render(f"{self.mission_points}", True, (0, 255, 0))
        self.scr.blit(points_text, (self.panel_x + 20, self.panel_y + 60))

        abilities_title = self.font_title.render("Способности", True, (255, 255, 255))
        self.scr.blit(abilities_title, (self.panel_x + 20, self.panel_y + 130))

        y_offset = self.panel_y + 180
        for key, ability in self.abilities.items():
            btn_color = (50, 50, 50) if self.active_ability != key else (0, 100, 0)
            pg.draw.rect(self.scr, btn_color, (self.panel_x + 20, y_offset, self.panel_width - 40, 60))
            pg.draw.rect(self.scr, (100, 100, 100), (self.panel_x + 20, y_offset, self.panel_width - 40, 60), 1)

            name_text = self.font_text.render(ability['name'], True, (255, 255, 255))
            cost_text = self.font_text.render(f"{ability['cost']} оч.", True, (255, 200, 0))
            
            self.scr.blit(name_text, (self.panel_x + 30, y_offset + 10))
            self.scr.blit(cost_text, (self.panel_x + 30, y_offset + 35))

            y_offset += 80

    def get_ability_info(self, ability_key):
        return self.abilities.get(ability_key)

    def deduct_points(self, cost):
        self.mission_points -= cost

    def reset(self):
        self.mission_points = 0
        self.total_cleared = 0
        self.active_ability = None