from turtle import Screen
import time
from snake import Snake
from food import Food
from scoreboard import ScoreBoard

my_screen = Screen()
my_screen.setup(width=600, height=600)
my_screen.bgcolor("black")
my_screen.title("Snake Game")
my_screen.tracer(0)

snake = Snake()
food = Food()
scoreboard = ScoreBoard()

my_screen.listen()
my_screen.onkey(snake.up, "Up")
my_screen.onkey(snake.down, "Down")
my_screen.onkey(snake.right, "Right")
my_screen.onkey(snake.left, "Left")

s_head = snake.head
game_is_on = True
while game_is_on:
    my_screen.update()
    time.sleep(0.1)
    snake.move()

    # Detect Collision with Food
    if s_head.distance(food) < 15:
        food.refresh()
        snake.extend_tail()
        scoreboard.increase_score()

    # Detect Collision with Wall
    if (not -300 <= s_head.xcor() < 290) or (not -300 <= s_head.ycor() <= 300):
        game_is_on = False
        scoreboard.game_over()

    # Detect Collision with Tail
    for segment in snake.segments[1:]:
        if s_head.distance(segment) < 10:
            game_is_on = False
            scoreboard.game_over()














my_screen.exitonclick()