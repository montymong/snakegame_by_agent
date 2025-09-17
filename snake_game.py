#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
贪吃蛇游戏
作者: MiniMax Agent
"""

import pygame
import random
import sys

# 初始化pygame
pygame.init()

# 游戏配置
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
CELL_SIZE = 20
CELL_NUMBER_X = WINDOW_WIDTH // CELL_SIZE
CELL_NUMBER_Y = WINDOW_HEIGHT // CELL_SIZE

# 颜色定义
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GRAY = (128, 128, 128)

# 方向定义
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

class Snake:
    def __init__(self):
        self.positions = [(CELL_NUMBER_X // 2, CELL_NUMBER_Y // 2)]
        self.direction = RIGHT
        self.grow = False
        
    def move(self):
        head_x, head_y = self.positions[0]
        new_head = (head_x + self.direction[0], head_y + self.direction[1])
        
        # 检查是否撞墙
        if (new_head[0] < 0 or new_head[0] >= CELL_NUMBER_X or 
            new_head[1] < 0 or new_head[1] >= CELL_NUMBER_Y):
            return False
            
        # 检查是否撞到自己
        if new_head in self.positions:
            return False
            
        self.positions.insert(0, new_head)
        
        if not self.grow:
            self.positions.pop()
        else:
            self.grow = False
            
        return True
    
    def change_direction(self, direction):
        # 防止反向移动
        if direction == UP and self.direction != DOWN:
            self.direction = direction
        elif direction == DOWN and self.direction != UP:
            self.direction = direction
        elif direction == LEFT and self.direction != RIGHT:
            self.direction = direction
        elif direction == RIGHT and self.direction != LEFT:
            self.direction = direction
    
    def grow_snake(self):
        self.grow = True
    
    def draw(self, screen):
        for i, position in enumerate(self.positions):
            x = position[0] * CELL_SIZE
            y = position[1] * CELL_SIZE
            
            if i == 0:  # 头部
                pygame.draw.rect(screen, GREEN, (x, y, CELL_SIZE, CELL_SIZE))
                pygame.draw.rect(screen, BLACK, (x, y, CELL_SIZE, CELL_SIZE), 2)
            else:  # 身体
                pygame.draw.rect(screen, BLUE, (x, y, CELL_SIZE, CELL_SIZE))
                pygame.draw.rect(screen, BLACK, (x, y, CELL_SIZE, CELL_SIZE), 1)

class Food:
    def __init__(self):
        self.position = self.generate_position()
    
    def generate_position(self):
        return (random.randint(0, CELL_NUMBER_X - 1), 
                random.randint(0, CELL_NUMBER_Y - 1))
    
    def regenerate(self, snake_positions):
        while True:
            new_position = self.generate_position()
            if new_position not in snake_positions:
                self.position = new_position
                break
    
    def draw(self, screen):
        x = self.position[0] * CELL_SIZE
        y = self.position[1] * CELL_SIZE
        pygame.draw.rect(screen, RED, (x, y, CELL_SIZE, CELL_SIZE))
        pygame.draw.rect(screen, BLACK, (x, y, CELL_SIZE, CELL_SIZE), 2)

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("贪吃蛇游戏")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.big_font = pygame.font.Font(None, 72)
        self.reset_game()
    
    def reset_game(self):
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.game_over = False
        self.paused = False
        
        # 确保食物不在蛇身上
        self.food.regenerate(self.snake.positions)
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return False
                elif event.key == pygame.K_SPACE:
                    if self.game_over:
                        self.reset_game()
                    else:
                        self.paused = not self.paused
                elif not self.game_over and not self.paused:
                    if event.key == pygame.K_UP or event.key == pygame.K_w:
                        self.snake.change_direction(UP)
                    elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                        self.snake.change_direction(DOWN)
                    elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                        self.snake.change_direction(LEFT)
                    elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                        self.snake.change_direction(RIGHT)
        return True
    
    def update(self):
        if self.game_over or self.paused:
            return
        
        # 移动蛇
        if not self.snake.move():
            self.game_over = True
            return
        
        # 检查是否吃到食物
        if self.snake.positions[0] == self.food.position:
            self.snake.grow_snake()
            self.score += 10
            self.food.regenerate(self.snake.positions)
    
    def draw(self):
        self.screen.fill(BLACK)
        
        # 绘制网格线
        for x in range(0, WINDOW_WIDTH, CELL_SIZE):
            pygame.draw.line(self.screen, GRAY, (x, 0), (x, WINDOW_HEIGHT))
        for y in range(0, WINDOW_HEIGHT, CELL_SIZE):
            pygame.draw.line(self.screen, GRAY, (0, y), (WINDOW_WIDTH, y))
        
        # 绘制游戏对象
        self.snake.draw(self.screen)
        self.food.draw(self.screen)
        
        # 绘制分数
        score_text = self.font.render(f"分数: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))
        
        # 绘制长度
        length_text = self.font.render(f"长度: {len(self.snake.positions)}", True, WHITE)
        self.screen.blit(length_text, (10, 50))
        
        # 绘制控制提示
        if not self.game_over:
            if self.paused:
                pause_text = self.big_font.render("游戏暂停", True, YELLOW)
                text_rect = pause_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
                self.screen.blit(pause_text, text_rect)
                
                resume_text = self.font.render("按空格键继续", True, WHITE)
                text_rect = resume_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 50))
                self.screen.blit(resume_text, text_rect)
            else:
                controls_text = self.font.render("方向键/WASD移动, 空格暂停, ESC退出", True, WHITE)
                self.screen.blit(controls_text, (10, WINDOW_HEIGHT - 30))
        else:
            # 游戏结束画面
            game_over_text = self.big_font.render("游戏结束!", True, RED)
            text_rect = game_over_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 50))
            self.screen.blit(game_over_text, text_rect)
            
            final_score_text = self.font.render(f"最终分数: {self.score}", True, WHITE)
            text_rect = final_score_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
            self.screen.blit(final_score_text, text_rect)
            
            restart_text = self.font.render("按空格键重新开始", True, WHITE)
            text_rect = restart_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 50))
            self.screen.blit(restart_text, text_rect)
        
        pygame.display.flip()
    
    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(10)  # 控制游戏速度
        
        pygame.quit()
        sys.exit()

def main():
    """主函数"""
    try:
        game = Game()
        game.run()
    except Exception as e:
        print(f"游戏运行出错: {e}")
        pygame.quit()
        sys.exit(1)

if __name__ == "__main__":
    main()