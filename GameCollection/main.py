import pygame
from pygame.locals import *
from game_2048 import Game2048
from snake_game import SnakeGame

# Screen dimensions
SCREEN_WIDTH = 960
SCREEN_HEIGHT = 600

# Colors
BG_COLOR = (50, 50, 50)
MENU_BG_COLOR = (30, 30, 30)
TEXT_COLOR = (255, 255, 255)
HIGHLIGHT_COLOR = (0, 200, 255)


class GameCollection:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption('Game Collection - Press TAB to switch games')
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont('Arial', 30)
        self.small_font = pygame.font.SysFont('Arial', 20)
        self.title_font = pygame.font.SysFont('Arial', 40, bold=True)
        
        # Game states: 'menu', '2048', 'snake'
        self.current_state = 'menu'
        self.selected_game = 0  # 0 for 2048, 1 for snake
        
        # Initialize games
        self.game_2048 = None
        self.snake_game = None
    
    def draw_menu(self):
        self.screen.fill(MENU_BG_COLOR)
        
        # Draw title
        title = self.title_font.render('Game Collection', True, HIGHLIGHT_COLOR)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 100))
        self.screen.blit(title, title_rect)
        
        # Draw game options
        games = ['1. 2048 Game', '2. Snake Game']
        y_start = 250
        for i, game in enumerate(games):
            color = HIGHLIGHT_COLOR if i == self.selected_game else TEXT_COLOR
            text = self.font.render(game, True, color)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y_start + i * 80))
            self.screen.blit(text, text_rect)
        
        # Draw instructions
        instructions = [
            'Controls:',
            'UP/DOWN - Select game',
            'ENTER - Start game',
            'TAB - Switch games while playing',
            'ESC - Return to menu / Quit'
        ]
        y = 450
        for instruction in instructions:
            text = self.small_font.render(instruction, True, (150, 150, 150))
            self.screen.blit(text, (50, y))
            y += 25
        
        pygame.display.update()
    
    def init_game_2048(self):
        self.game_2048 = Game2048(screen=self.screen, standalone=False)
        self.game_2048.font = pygame.font.SysFont('Arial', 30)
        self.game_2048.tile_font = pygame.font.SysFont('Arial', 40, bold=True)
        # Adjust cell size for the collection screen
        self.game_2048.cell_size = 100
        self.game_2048.padding = 10
        self.game_2048.board_size = 4 * self.game_2048.cell_size + 5 * self.game_2048.padding
    
    def init_snake_game(self):
        self.snake_game = SnakeGame(screen=self.screen, standalone=False)
        self.snake_game.font = pygame.font.SysFont('Arial', 20)
    
    def draw_switch_notification(self):
        # Draw a small notification at the top
        notification = self.small_font.render('Press TAB to switch games | ESC for menu', True, (255, 255, 0))
        self.screen.blit(notification, (10, 5))
    
    def run_game_2048(self):
        if self.game_2048 is None:
            self.init_game_2048()
        
        for event in pygame.event.get():
            if event.type == QUIT:
                return 'quit'
            elif event.type == KEYDOWN:
                if event.key == K_TAB:
                    self.current_state = 'snake'
                    if self.snake_game is None:
                        self.init_snake_game()
                    return
                elif event.key == K_ESCAPE:
                    self.current_state = 'menu'
                    return
                else:
                    result = self.game_2048.handle_event(event)
                    if result == 'quit':
                        return 'quit'
        
        self.game_2048.draw_board()
        self.draw_switch_notification()
        pygame.display.update()
    
    def run_snake_game(self):
        if self.snake_game is None:
            self.init_snake_game()
        
        for event in pygame.event.get():
            if event.type == QUIT:
                return 'quit'
            elif event.type == KEYDOWN:
                if event.key == K_TAB:
                    self.current_state = '2048'
                    if self.game_2048 is None:
                        self.init_game_2048()
                    return
                elif event.key == K_ESCAPE:
                    self.current_state = 'menu'
                    return
                else:
                    self.snake_game.handle_event(event)
        
        self.snake_game.update()
        self.draw_switch_notification()
    
    def run(self):
        running = True
        
        while running:
            if self.current_state == 'menu':
                for event in pygame.event.get():
                    if event.type == QUIT:
                        running = False
                    elif event.type == KEYDOWN:
                        if event.key == K_ESCAPE:
                            running = False
                        elif event.key == K_UP:
                            self.selected_game = (self.selected_game - 1) % 2
                        elif event.key == K_DOWN:
                            self.selected_game = (self.selected_game + 1) % 2
                        elif event.key == K_RETURN:
                            if self.selected_game == 0:
                                self.current_state = '2048'
                                if self.game_2048 is None:
                                    self.init_game_2048()
                            else:
                                self.current_state = 'snake'
                                if self.snake_game is None:
                                    self.init_snake_game()
                
                self.draw_menu()
                
            elif self.current_state == '2048':
                result = self.run_game_2048()
                if result == 'quit':
                    running = False
                    
            elif self.current_state == 'snake':
                result = self.run_snake_game()
                if result == 'quit':
                    running = False
            
            self.clock.tick(30)
        
        # Save scores before quitting
        if self.game_2048:
            self.game_2048.save_score()
        
        pygame.quit()


if __name__ == '__main__':
    app = GameCollection()
    app.run()
