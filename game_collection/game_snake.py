import pygame
import time
import numpy as np
from pygame.locals import *

BOARDWIDTH = 48
BOARDHEIGHT = 28

class Food:
    def __init__(self):
        self.item = (4, 5)
        
    def _draw(self, screen, i, j):
        color = 255, 0, 255
        radius = 10
        width = 10
        position = 10 + 20 * i, 10 + 20 * j
        pygame.draw.circle(screen, color, position, radius, width)
        
    def update(self, screen, enlarge, snack):
        if enlarge:
            self.item = np.random.randint(1, BOARDWIDTH - 2), np.random.randint(1, BOARDHEIGHT - 2)
            while self.item in snack.item:
                self.item = np.random.randint(1, BOARDWIDTH - 2), np.random.randint(1, BOARDHEIGHT - 2)
        self._draw(screen, self.item[0], self.item[1])

class Snack:
    def __init__(self):
        self.item = [(3, 25), (2, 25), (1, 25), (1, 24)]
        self.x = 0
        self.y = -1
        
    def move(self, enlarge):
        if not enlarge:
            self.item.pop()
        head = (self.item[0][0] + self.x, self.item[0][1] + self.y)
        self.item.insert(0, head)
        
    def eat_food(self, food):
        snack_x, snack_y = self.item[0]
        food_x, food_y = food.item
        if (food_x == snack_x) and (food_y == snack_y):
            return 1
        else:
            return 0
            
    def toward(self, x, y):
        if self.x * x >= 0 and self.y * y >= 0:
            self.x = x
            self.y = y
            
    def get_head(self):
        return self.item[0]
        
    def draw(self, screen):
        radius = 15
        width = 15
        color = 255, 0, 0
        position = 10 + 20 * self.item[0][0], 10 + 20 * self.item[0][1]
        pygame.draw.circle(screen, color, position, radius, width)
        radius = 10
        width = 10
        color = 255, 255, 0
        for i, j in self.item[1:]:
            position = 10 + 20 * i, 10 + 20 * j
            pygame.draw.circle(screen, color, position, radius, width)

class GameSnake:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont('Arial', 20)
        self.font_large = pygame.font.SysFont('Arial', 40)
        self.reset()
        
    def reset(self):
        self.snack = Snack()
        self.food = Food()
        self.score = 0
        self.is_fail = False
        self.last_move_time = time.time()
        self.move_delay = 0.1
        
    def init_board(self):
        board_width = BOARDWIDTH
        board_height = BOARDHEIGHT
        color = 10, 255, 255
        width = 0
        for i in range(board_width):
            pos = i * 20, 0, 20, 20
            pygame.draw.rect(self.screen, color, pos, width)
            pos = i * 20, (board_height - 1) * 20, 20, 20
            pygame.draw.rect(self.screen, color, pos, width)
        for i in range(board_height - 1):
            pos = 0, 20 + i * 20, 20, 20
            pygame.draw.rect(self.screen, color, pos, width)
            pos = (board_width - 1) * 20, 20 + i * 20, 20, 20
            pygame.draw.rect(self.screen, color, pos, width)
            
    def game_over(self):
        broad_x, broad_y = self.snack.get_head()
        flag = 0
        old = len(self.snack.item)
        new = len(set(self.snack.item))
        if new < old:
            flag = 1
        if broad_x == 0 or broad_x == BOARDWIDTH - 1:
            flag = 1
        if broad_y == 0 or broad_y == BOARDHEIGHT - 1:
            flag = 1
        return flag == 1
        
    def print_text(self, x, y, text, color=(255, 0, 0)):
        imgText = self.font.render(text, True, color)
        self.screen.blit(imgText, (x, y))
        
    def handle_input(self, keys):
        if keys[K_w] or keys[K_UP]:
            self.snack.toward(0, -1)
        elif keys[K_s] or keys[K_DOWN]:
            self.snack.toward(0, 1)
        elif keys[K_a] or keys[K_LEFT]:
            self.snack.toward(-1, 0)
        elif keys[K_d] or keys[K_RIGHT]:
            self.snack.toward(1, 0)
        elif keys[K_r]:
            self.reset()
            
    def update(self):
        current_time = time.time()
        if current_time - self.last_move_time >= self.move_delay:
            self.last_move_time = current_time
            if not self.is_fail:
                enlarge = self.snack.eat_food(self.food)
                if enlarge:
                    self.score += 100
                self.food.update(self.screen, enlarge, self.snack)
                self.snack.move(enlarge)
                self.is_fail = self.game_over()
                
    def draw(self):
        self.screen.fill((0, 0, 100))
        self.init_board()
        
        text = f"Score: {self.score}  |  WASD/Arrows: Move | R: Reset | ESC: Switch Game"
        self.print_text(0, 0, text)
        
        if self.is_fail:
            game_over_text = self.font_large.render("GAME OVER", True, (255, 255, 255))
            text_rect = game_over_text.get_rect(center=(BOARDWIDTH * 10, BOARDHEIGHT * 10))
            self.screen.blit(game_over_text, text_rect)
            hint_text = self.font.render("Press R to restart", True, (200, 200, 200))
            hint_rect = hint_text.get_rect(center=(BOARDWIDTH * 10, BOARDHEIGHT * 10 + 40))
            self.screen.blit(hint_text, hint_rect)
        else:
            self.food.update(self.screen, False, self.snack)
            self.snack.draw(self.screen)
