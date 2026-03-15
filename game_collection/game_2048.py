import pygame
import numpy as np
import copy
import os

CELL_SIZE = 100
GRID_SIZE = 4
MARGIN = 10
HEADER_HEIGHT = 80
WINDOW_SIZE = GRID_SIZE * CELL_SIZE + (GRID_SIZE + 1) * MARGIN
TOTAL_HEIGHT = WINDOW_SIZE + HEADER_HEIGHT

COLORS = {
    0: (205, 193, 180),
    2: (238, 228, 218),
    4: (237, 224, 200),
    8: (242, 177, 121),
    16: (245, 149, 99),
    32: (246, 124, 95),
    64: (246, 94, 59),
    128: (237, 207, 114),
    256: (237, 204, 97),
    512: (237, 200, 80),
    1024: (237, 197, 63),
    2048: (237, 194, 46),
}

TEXT_COLORS = {
    2: (119, 110, 101),
    4: (119, 110, 101),
}

class Game2048:
    def __init__(self, screen):
        self.screen = screen
        self.font_large = pygame.font.SysFont('Arial', 40, bold=True)
        self.font_small = pygame.font.SysFont('Arial', 24)
        self.font_score = pygame.font.SysFont('Arial', 28, bold=True)
        self.reset()
        
    def reset(self):
        self.board = np.zeros((GRID_SIZE, GRID_SIZE), dtype=int)
        self.score = 0
        self.win = False
        self.game_over = False
        self.add_random_tile()
        self.add_random_tile()
        
    def add_random_tile(self):
        empty_cells = []
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                if self.board[i, j] == 0:
                    empty_cells.append((i, j))
        if empty_cells:
            i, j = empty_cells[np.random.randint(len(empty_cells))]
            self.board[i, j] = np.random.choice([2, 2, 2, 4])
            
    def move_left(self):
        changed = False
        for i in range(GRID_SIZE):
            row = self.board[i, :]
            new_row = []
            merged = []
            for val in row:
                if val != 0:
                    if new_row and new_row[-1] == val and not merged[-1]:
                        new_row[-1] *= 2
                        self.score += new_row[-1]
                        merged[-1] = True
                        if new_row[-1] == 2048:
                            self.win = True
                    else:
                        new_row.append(val)
                        merged.append(False)
            new_row += [0] * (GRID_SIZE - len(new_row))
            if not np.array_equal(row, new_row):
                changed = True
            self.board[i, :] = new_row
        return changed
        
    def move_right(self):
        self.board = self.board[:, ::-1]
        changed = self.move_left()
        self.board = self.board[:, ::-1]
        return changed
        
    def move_up(self):
        self.board = self.board.T
        changed = self.move_left()
        self.board = self.board.T
        return changed
        
    def move_down(self):
        self.board = self.board.T
        changed = self.move_right()
        self.board = self.board.T
        return changed
        
    def can_move(self):
        if (self.board == 0).any():
            return True
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE - 1):
                if self.board[i, j] == self.board[i, j + 1]:
                    return True
        for i in range(GRID_SIZE - 1):
            for j in range(GRID_SIZE):
                if self.board[i, j] == self.board[i + 1, j]:
                    return True
        return False
        
    def handle_input(self, key):
        if self.game_over or self.win:
            if key == pygame.K_r:
                self.reset()
            return
            
        changed = False
        if key == pygame.K_LEFT or key == pygame.K_a:
            changed = self.move_left()
        elif key == pygame.K_RIGHT or key == pygame.K_d:
            changed = self.move_right()
        elif key == pygame.K_UP or key == pygame.K_w:
            changed = self.move_up()
        elif key == pygame.K_DOWN or key == pygame.K_s:
            changed = self.move_down()
            
        if changed:
            self.add_random_tile()
            if not self.can_move():
                self.game_over = True
                
    def draw(self):
        self.screen.fill((250, 248, 239))
        
        title = self.font_large.render('2048', True, (119, 110, 101))
        self.screen.blit(title, (MARGIN, 15))
        
        score_text = self.font_score.render(f'Score: {self.score}', True, (119, 110, 101))
        self.screen.blit(score_text, (WINDOW_SIZE - score_text.get_width() - MARGIN, 20))
        
        hint = self.font_small.render('Arrow Keys/WASD: Move | R: Reset | ESC: Switch Game', True, (150, 150, 150))
        self.screen.blit(hint, (MARGIN, 55))
        
        grid_x = MARGIN
        grid_y = HEADER_HEIGHT
        
        pygame.draw.rect(self.screen, (187, 173, 160), 
                        (grid_x, grid_y, WINDOW_SIZE - MARGIN, WINDOW_SIZE - MARGIN), 
                        border_radius=6)
        
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                x = grid_x + MARGIN + j * (CELL_SIZE + MARGIN)
                y = grid_y + MARGIN + i * (CELL_SIZE + MARGIN)
                value = self.board[i, j]
                color = COLORS.get(value, (60, 58, 50))
                pygame.draw.rect(self.screen, color, (x, y, CELL_SIZE, CELL_SIZE), border_radius=6)
                
                if value != 0:
                    text_color = TEXT_COLORS.get(value, (255, 255, 255))
                    if value >= 1024:
                        font = pygame.font.SysFont('Arial', 28, bold=True)
                    elif value >= 128:
                        font = pygame.font.SysFont('Arial', 32, bold=True)
                    else:
                        font = self.font_large
                    text = font.render(str(value), True, text_color)
                    text_rect = text.get_rect(center=(x + CELL_SIZE // 2, y + CELL_SIZE // 2))
                    self.screen.blit(text, text_rect)
                    
        if self.win:
            self.draw_overlay('You Win!', 'Press R to restart')
        elif self.game_over:
            self.draw_overlay('Game Over!', 'Press R to restart')
            
    def draw_overlay(self, title, subtitle):
        overlay = pygame.Surface((WINDOW_SIZE - MARGIN, WINDOW_SIZE - MARGIN))
        overlay.fill((255, 255, 255))
        overlay.set_alpha(180)
        self.screen.blit(overlay, (MARGIN, HEADER_HEIGHT))
        
        title_text = self.font_large.render(title, True, (119, 110, 101))
        title_rect = title_text.get_rect(center=(WINDOW_SIZE // 2, HEADER_HEIGHT + (WINDOW_SIZE - HEADER_HEIGHT) // 2 - 20))
        self.screen.blit(title_text, title_rect)
        
        sub_text = self.font_small.render(subtitle, True, (150, 150, 150))
        sub_rect = sub_text.get_rect(center=(WINDOW_SIZE // 2, HEADER_HEIGHT + (WINDOW_SIZE - HEADER_HEIGHT) // 2 + 20))
        self.screen.blit(sub_text, sub_rect)
