import pygame
import time
import numpy as np
from pygame.locals import *

# Board dimensions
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


class Snake:
    def __init__(self):
        self.item = [(3, 25), (2, 25), (1, 25), (1, 24)]
        self.x = 0
        self.y = -1
        self.score = 0

    def move(self, enlarge):
        if not enlarge:
            self.item.pop()
        head = (self.item[0][0] + self.x, self.item[0][1] + self.y)
        self.item.insert(0, head)

    def eat_food(self, food):
        snake_x, snake_y = self.item[0]
        food_x, food_y = food.item
        if (food_x == snake_x) and (food_y == snake_y):
            self.score += 100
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


class SnakeGame:
    def __init__(self, screen=None, standalone=True):
        self.snake = None
        self.food = None
        self.is_fail = False
        self.standalone = standalone
        self.screen = screen
        self.font = None
        self.clock = pygame.time.Clock()
        self.last_update = 0
        
        if standalone and screen is None:
            pygame.init()
            self.screen = pygame.display.set_mode((BOARDWIDTH * 20, BOARDHEIGHT * 20))
            pygame.display.set_caption('Snake Game')
            self.font = pygame.font.SysFont('SimHei', 20)
        
        self.reset_game()
    
    def reset_game(self):
        self.snake = Snake()
        self.food = Food()
        self.is_fail = False
    
    def init_board(self, screen):
        board_width = BOARDWIDTH
        board_height = BOARDHEIGHT
        color = 10, 255, 255
        width = 0
        for i in range(board_width):
            pos = i * 20, 0, 20, 20
            pygame.draw.rect(screen, color, pos, width)
            pos = i * 20, (board_height - 1) * 20, 20, 20
            pygame.draw.rect(screen, color, pos, width)
        for i in range(board_height - 1):
            pos = 0, 20 + i * 20, 20, 20
            pygame.draw.rect(screen, color, pos, width)
            pos = (board_width - 1) * 20, 20 + i * 20, 20, 20
            pygame.draw.rect(screen, color, pos, width)
    
    def game_over(self):
        broad_x, broad_y = self.snake.get_head()
        flag = 0
        old = len(self.snake.item)
        new = len(set(self.snake.item))
        if new < old:
            flag = 1
        if broad_x == 0 or broad_x == BOARDWIDTH - 1:
            flag = 1
        if broad_y == 0 or broad_y == BOARDHEIGHT - 1:
            flag = 1
        return flag == 1
    
    def print_text(self, screen, font, x, y, text, color=(255, 0, 0)):
        imgText = font.render(text, True, color)
        screen.blit(imgText, (x, y))
    
    def handle_key(self, keys):
        if keys[K_w] or keys[K_UP]:
            self.snake.toward(0, -1)
        elif keys[K_s] or keys[K_DOWN]:
            self.snake.toward(0, 1)
        elif keys[K_a] or keys[K_LEFT]:
            self.snake.toward(-1, 0)
        elif keys[K_d] or keys[K_RIGHT]:
            self.snake.toward(1, 0)
        elif keys[K_r]:
            self.reset_game()
    
    def handle_event(self, event):
        if event.type == KEYDOWN:
            if event.key == K_r:
                self.reset_game()
    
    def update(self):
        current_time = time.time()
        if current_time - self.last_update < 0.1:
            return
        self.last_update = current_time
        
        if self.screen is None:
            return
        
        self.screen.fill((0, 0, 100))
        self.init_board(self.screen)
        
        keys = pygame.key.get_pressed()
        self.handle_key(keys)
        
        if self.is_fail:
            if self.font:
                font2 = pygame.font.Font(None, 40)
                self.print_text(self.screen, self.font, 0, 0, f"Score: {self.snake.score}")
                self.print_text(self.screen, font2, 400, 200, "GAME OVER")
            else:
                font = pygame.font.SysFont('Arial', 40)
                text = font.render("GAME OVER - Press R to restart", True, (255, 0, 0))
                text_rect = text.get_rect(center=(BOARDWIDTH * 10, BOARDHEIGHT * 10))
                self.screen.blit(text, text_rect)
        else:
            enlarge = self.snake.eat_food(self.food)
            if self.font:
                text = f"Score: {self.snake.score}"
                self.print_text(self.screen, self.font, 0, 0, text)
            else:
                font = pygame.font.SysFont('Arial', 20)
                text = font.render(f"Score: {self.snake.score}", True, (255, 255, 255))
                self.screen.blit(text, (10, 10))
            
            self.food.update(self.screen, enlarge, self.snake)
            self.snake.move(enlarge)
            self.is_fail = self.game_over()
            self.snake.draw(self.screen)
        
        pygame.display.update()
    
    def run(self):
        if not self.standalone:
            return
        
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                else:
                    self.handle_event(event)
            
            self.update()
            self.clock.tick(30)
        
        pygame.quit()


if __name__ == '__main__':
    game = SnakeGame()
    game.run()
