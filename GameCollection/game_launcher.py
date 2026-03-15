import pygame
import sys
import os
from pygame.locals import *

os.chdir(os.path.dirname(os.path.abspath(__file__)))

from game_2048 import main as game_2048_main
from snack_pygame import main as snake_main

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (100, 100, 100)
LIGHT_GRAY = (150, 150, 150)
BLUE = (0, 100, 200)
LIGHT_BLUE = (0, 150, 255)

pygame.init()

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption('Game Collection')

def draw_text(text, font, color, x, y, center=True):
    img = font.render(text, True, color)
    rect = img.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    screen.blit(img, rect)
    return rect

def draw_button(text, x, y, width, height, color, hover_color, font, mouse_pos, mouse_click):
    rect = pygame.Rect(x, y, width, height)
    if rect.collidepoint(mouse_pos):
        pygame.draw.rect(screen, hover_color, rect, border_radius=10)
        if mouse_click:
            return True
    else:
        pygame.draw.rect(screen, color, rect, border_radius=10)
    draw_text(text, font, WHITE, x + width // 2, y + height // 2)
    return False

def main_menu():
    title_font = pygame.font.SysFont('Arial', 60, bold=True)
    button_font = pygame.font.SysFont('Arial', 30)
    small_font = pygame.font.SysFont('Arial', 20)
    
    clock = pygame.time.Clock()
    
    while True:
        screen.fill((20, 20, 40))
        
        mouse_pos = pygame.mouse.get_pos()
        mouse_click = False
        
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == MOUSEBUTTONDOWN:
                if event.button == 1:
                    mouse_click = True
        
        draw_text('Game Collection', title_font, WHITE, WINDOW_WIDTH // 2, 100)
        
        if draw_button('2048', 300, 200, 200, 60, BLUE, LIGHT_BLUE, button_font, mouse_pos, mouse_click):
            return '2048'
        
        if draw_button('Snake', 300, 300, 200, 60, BLUE, LIGHT_BLUE, button_font, mouse_pos, mouse_click):
            return 'snake'
        
        if draw_button('Exit', 300, 400, 200, 60, GRAY, LIGHT_GRAY, button_font, mouse_pos, mouse_click):
            pygame.quit()
            sys.exit()
        
        draw_text('Press TAB to switch games while playing', small_font, LIGHT_GRAY, WINDOW_WIDTH // 2, 550)
        
        pygame.display.update()
        clock.tick(30)

def run_game(game_name):
    pygame.display.quit()
    pygame.quit()
    pygame.init()
    
    while True:
        if game_name == '2048':
            result = game_2048_main(return_to_menu=True)
        elif game_name == 'snake':
            result = snake_main(return_menu=True)
        
        if result == 'menu':
            break
        elif result == 'snake':
            game_name = 'snake'
        elif result == '2048':
            game_name = '2048'
        
        pygame.display.quit()
        pygame.quit()
        pygame.init()
    
    pygame.display.quit()
    pygame.quit()
    pygame.init()
    global screen
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption('Game Collection')

def main():
    while True:
        game = main_menu()
        run_game(game)

if __name__ == '__main__':
    main()
