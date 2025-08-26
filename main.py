from turtle import  Screen
from snake import Snake
from Food import Food
from scoreboard import Scoreboard
import time

food=Food()
screen=Screen()
scoreboard=Scoreboard()
screen.setup(600,600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)
snake=Snake()
screen.listen()
screen.onkey(snake.up,"Up")
screen.onkey(snake.down,"Down")
screen.onkey(snake.left,"Left")
screen.onkey(snake.right,"Right")
game_is_on=True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()
#     collision detect
    if snake.head.distance(food)<15:
        food.refresh()
        scoreboard.incscore()
        snake.extend()
# COLLISION WITH WALL
    if snake.head.xcor()> 280 or snake.head.ycor()> 280 or snake.head.ycor()<-280 or snake.head.xcor()<-280:
        scoreboard.reset_score()
        snake.reset()

# tail
    for segment in snake.segments:
        if snake.head==snake.head:
            pass
        elif snake.head.distance(segment)<10:
            scoreboard.reset_score()
            snake.reset()



screen.exitonclick()