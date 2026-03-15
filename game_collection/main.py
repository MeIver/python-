import pygame
import sys
from pygame.locals import *

from game_2048 import Game2048
from game_snake import GameSnake, BOARDWIDTH, BOARDHEIGHT

SCREEN_WIDTH_2048 = 440
SCREEN_HEIGHT_2048 = 520

SCREEN_WIDTH_SNAKE = BOARDWIDTH * 20
SCREEN_HEIGHT_SNAKE = BOARDHEIGHT * 20

class GameCollection:
    def __init__(self):
        pygame.init()
        self.current_game = 'menu'
        self.screen = None
        self.game_2048 = None
        self.game_snake = None
        self.font_large = pygame.font.SysFont('Arial', 48, bold=True)
        self.font_medium = pygame.font.SysFont('Arial', 32)
        self.font_small = pygame.font.SysFont('Arial', 24)
        
    def create_screen(self, width, height, title):
        screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption(title)
        return screen
        
    def draw_menu(self):
        self.screen.fill((250, 248, 239))
        
        title = self.font_large.render('Game Collection', True, (119, 110, 101))
        title_rect = title.get_rect(center=(SCREEN_WIDTH_2048 // 2, 100))
        self.screen.blit(title, title_rect)
        
        games = [
            ('1. 2048', 'Press 1 to play'),
            ('2. Snake', 'Press 2 to play'),
        ]
        
        y_pos = 200
        for game_name, hint in games:
            name_text = self.font_medium.render(game_name, True, (119, 110, 101))
            name_rect = name_text.get_rect(center=(SCREEN_WIDTH_2048 // 2, y_pos))
            self.screen.blit(name_text, name_rect)
            
            hint_text = self.font_small.render(hint, True, (150, 150, 150))
            hint_rect = hint_text.get_rect(center=(SCREEN_WIDTH_2048 // 2, y_pos + 35))
            self.screen.blit(hint_text, hint_rect)
            
            y_pos += 100
            
        exit_text = self.font_small.render('Press ESC to exit', True, (150, 150, 150))
        exit_rect = exit_text.get_rect(center=(SCREEN_WIDTH_2048 // 2, y_pos + 50))
        self.screen.blit(exit_text, exit_rect)
        
    def run(self):
        clock = pygame.time.Clock()
        
        while True:
            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                    sys.exit()
                    
                if event.type == KEYDOWN:
                    if event.key == K_ESCAPE:
                        if self.current_game == 'menu':
                            pygame.quit()
                            sys.exit()
                        else:
                            self.current_game = 'menu'
                            self.screen = self.create_screen(SCREEN_WIDTH_2048, SCREEN_HEIGHT_2048, 'Game Collection')
                            
                    elif self.current_game == 'menu':
                        if event.key == K_1:
                            self.current_game = '2048'
                            self.screen = self.create_screen(SCREEN_WIDTH_2048, SCREEN_HEIGHT_2048, '2048')
                            self.game_2048 = Game2048(self.screen)
                        elif event.key == K_2:
                            self.current_game = 'snake'
                            self.screen = self.create_screen(SCREEN_WIDTH_SNAKE, SCREEN_HEIGHT_SNAKE, 'Snake')
                            self.game_snake = GameSnake(self.screen)
                            
                    elif self.current_game == '2048':
                        self.game_2048.handle_input(event.key)
                        
                    elif self.current_game == 'snake':
                        if event.key == K_r:
                            self.game_snake.reset()
                            
            if self.current_game == 'menu':
                self.screen = self.screen or self.create_screen(SCREEN_WIDTH_2048, SCREEN_HEIGHT_2048, 'Game Collection')
                self.draw_menu()
            elif self.current_game == '2048':
                self.game_2048.draw()
            elif self.current_game == 'snake':
                keys = pygame.key.get_pressed()
                self.game_snake.handle_input(keys)
                self.game_snake.update()
                self.game_snake.draw()
                
            pygame.display.update()
            clock.tick(60)

if __name__ == '__main__':
    collection = GameCollection()
    collection.run()
