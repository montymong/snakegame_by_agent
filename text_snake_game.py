#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文本版贪吃蛇游戏
作者: MiniMax Agent
"""

import random
import time
import sys
import os
import termios
import tty
import select

class TextSnakeGame:
    def __init__(self, width=20, height=15):
        self.width = width
        self.height = height
        self.snake = [(width//2, height//2)]
        self.direction = (1, 0)  # 右
        self.food = self.generate_food()
        self.score = 0
        self.game_over = False
        
        # 保存终端设置
        self.old_settings = termios.tcgetattr(sys.stdin)
        
    def generate_food(self):
        """生成食物位置"""
        while True:
            food = (random.randint(0, self.width-1), random.randint(0, self.height-1))
            if food not in self.snake:
                return food
    
    def get_input(self):
        """非阻塞获取用户输入"""
        if select.select([sys.stdin], [], [], 0) == ([sys.stdin], [], []):
            return sys.stdin.read(1)
        return None
    
    def update_direction(self, key):
        """更新移动方向"""
        if key == 'w' and self.direction != (0, 1):  # 上
            self.direction = (0, -1)
        elif key == 's' and self.direction != (0, -1):  # 下
            self.direction = (0, 1)
        elif key == 'a' and self.direction != (1, 0):  # 左
            self.direction = (-1, 0)
        elif key == 'd' and self.direction != (-1, 0):  # 右
            self.direction = (1, 0)
    
    def move_snake(self):
        """移动蛇"""
        head = self.snake[0]
        new_head = (head[0] + self.direction[0], head[1] + self.direction[1])
        
        # 检查边界碰撞
        if (new_head[0] < 0 or new_head[0] >= self.width or 
            new_head[1] < 0 or new_head[1] >= self.height):
            self.game_over = True
            return
        
        # 检查自身碰撞
        if new_head in self.snake:
            self.game_over = True
            return
        
        self.snake.insert(0, new_head)
        
        # 检查是否吃到食物
        if new_head == self.food:
            self.score += 10
            self.food = self.generate_food()
        else:
            self.snake.pop()
    
    def draw(self):
        """绘制游戏界面"""
        # 清屏
        os.system('clear' if os.name == 'posix' else 'cls')
        
        # 绘制顶部边框
        print('┌' + '─' * (self.width * 2) + '┐')
        
        # 绘制游戏区域
        for y in range(self.height):
            print('│', end='')
            for x in range(self.width):
                if (x, y) == self.snake[0]:  # 蛇头
                    print('●●', end='')
                elif (x, y) in self.snake:   # 蛇身
                    print('○○', end='')
                elif (x, y) == self.food:    # 食物
                    print('🍎', end='')
                else:                        # 空地
                    print('  ', end='')
            print('│')
        
        # 绘制底部边框
        print('└' + '─' * (self.width * 2) + '┘')
        
        # 显示游戏信息
        print(f'分数: {self.score}  长度: {len(self.snake)}')
        print('控制: WASD移动, Q退出')
        
        if self.game_over:
            print('\n游戏结束! 按R重新开始, 按Q退出')
    
    def reset_terminal(self):
        """恢复终端设置"""
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, self.old_settings)
    
    def setup_terminal(self):
        """设置终端为非阻塞模式"""
        tty.setraw(sys.stdin.fileno())
    
    def run(self):
        """运行游戏"""
        try:
            self.setup_terminal()
            
            while True:
                self.draw()
                
                if self.game_over:
                    # 游戏结束，等待用户选择
                    key = sys.stdin.read(1).lower()
                    if key == 'q':
                        break
                    elif key == 'r':
                        # 重新开始
                        self.__init__(self.width, self.height)
                        continue
                else:
                    # 正常游戏中
                    key = self.get_input()
                    if key:
                        key = key.lower()
                        if key == 'q':
                            break
                        else:
                            self.update_direction(key)
                    
                    self.move_snake()
                    time.sleep(0.2)  # 控制游戏速度
        
        except KeyboardInterrupt:
            pass
        finally:
            self.reset_terminal()
            print('\n感谢游玩!')

def main():
    """主函数"""
    print("=== 文本版贪吃蛇游戏 ===")
    print("控制说明:")
    print("W - 向上移动")
    print("S - 向下移动") 
    print("A - 向左移动")
    print("D - 向右移动")
    print("Q - 退出游戏")
    print("\n按回车键开始游戏...")
    input()
    
    try:
        game = TextSnakeGame()
        game.run()
    except Exception as e:
        print(f"游戏运行错误: {e}")

if __name__ == "__main__":
    main()
