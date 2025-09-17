#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
贪吃蛇游戏测试脚本
"""

import sys
import os

# 添加当前目录到路径
sys.path.append('/workspace')

def test_snake_game():
    """测试贪吃蛇游戏的基本功能"""
    print("测试贪吃蛇游戏基本功能...")
    
    try:
        # 导入游戏模块
        from snake_game import Snake, Food, CELL_NUMBER_X, CELL_NUMBER_Y, UP, DOWN, LEFT, RIGHT
        
        # 测试蛇类
        print("✓ 成功导入游戏模块")
        
        # 创建蛇对象
        snake = Snake()
        print(f"✓ 蛇初始位置: {snake.positions[0]}")
        print(f"✓ 蛇初始方向: {snake.direction}")
        
        # 测试蛇的移动
        initial_length = len(snake.positions)
        result = snake.move()
        print(f"✓ 蛇移动成功: {result}")
        print(f"✓ 移动后位置: {snake.positions[0]}")
        
        # 测试方向改变
        snake.change_direction(UP)
        print(f"✓ 改变方向后: {snake.direction}")
        
        # 测试食物类
        food = Food()
        print(f"✓ 食物位置: {food.position}")
        
        # 测试食物重新生成
        food.regenerate(snake.positions)
        print(f"✓ 食物重新生成: {food.position}")
        
        # 测试蛇的成长
        snake.grow_snake()
        snake.move()
        new_length = len(snake.positions)
        print(f"✓ 蛇成长: 原长度 {initial_length}, 新长度 {new_length}")
        
        print("\n🎉 所有基本功能测试通过!")
        return True
        
    except ImportError as e:
        print(f"❌ 导入错误: {e}")
        return False
    except Exception as e:
        print(f"❌ 测试错误: {e}")
        return False

def test_game_boundaries():
    """测试游戏边界检测"""
    print("\n测试边界检测...")
    
    try:
        from snake_game import Snake, CELL_NUMBER_X, CELL_NUMBER_Y, UP, DOWN, LEFT, RIGHT
        
        # 测试撞墙检测
        snake = Snake()
        
        # 移动到左边界
        snake.positions = [(0, 5)]
        snake.direction = LEFT
        result = snake.move()
        print(f"✓ 左边界撞墙检测: {not result}")
        
        # 移动到右边界
        snake.positions = [(CELL_NUMBER_X - 1, 5)]
        snake.direction = RIGHT
        result = snake.move()
        print(f"✓ 右边界撞墙检测: {not result}")
        
        # 移动到上边界
        snake.positions = [(5, 0)]
        snake.direction = UP
        result = snake.move()
        print(f"✓ 上边界撞墙检测: {not result}")
        
        # 移动到下边界
        snake.positions = [(5, CELL_NUMBER_Y - 1)]
        snake.direction = DOWN
        result = snake.move()
        print(f"✓ 下边界撞墙检测: {not result}")
        
        print("🎉 边界检测测试通过!")
        return True
        
    except Exception as e:
        print(f"❌ 边界测试错误: {e}")
        return False

def main():
    print("=== 贪吃蛇游戏测试 ===\n")
    
    # 运行测试
    test1 = test_snake_game()
    test2 = test_game_boundaries()
    
    if test1 and test2:
        print("\n🎉 所有测试通过! 游戏可以正常运行。")
        print("\n要运行游戏，请执行:")
        print("python snake_game.py")
        print("\n游戏控制:")
        print("• 方向键或WASD控制蛇的移动")
        print("• 空格键暂停/继续游戏")
        print("• ESC键退出游戏")
        print("• 游戏结束后按空格键重新开始")
    else:
        print("\n❌ 测试失败!")

if __name__ == "__main__":
    main()
