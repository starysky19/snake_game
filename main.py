# Snake Game
from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import ScoreBoard
import winsound
import time

FOOD_SOUND = "smb_coin.wav"
GAME_OVER_SOUND = "smb_mariodie.wav"

screen= Screen()
screen.setup(600, 600)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0)

snake = Snake()
food = Food()
scoreboard = ScoreBoard()

screen.listen()
screen.onkey(snake.up,"Up")
screen.onkey(snake.down,"Down")
screen.onkey(snake.left,"Left")
screen.onkey(snake.right,"Right")

game_is_on = True

# def ask_to_restart_game():
#     permission_ans = input("Do you want to play again?").lower()
#     if permission_ans == "yes":
#         scoreboard.reset_score()
#         snake.reset_snake()
#     else:
#         game_is_on = False
#         winsound.PlaySound(GAME_OVER_SOUND, winsound.SND_ASYNC)
#         scoreboard.game_over()

while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()

    # Detect collision with food
    if snake.head.distance(food) < 15:
        food.refresh()
        winsound.PlaySound(FOOD_SOUND, winsound.SND_ASYNC)
        snake.extend()
        scoreboard.increase_score()

    # Detect collision with wall
    if snake.head.xcor()> 280 or snake.head.xcor()< -280 or snake.head.ycor()> 280 or snake.head.ycor()< -280:
        scoreboard.reset_score()
        snake.reset_snake()

    # ANGELA's method
    # Detect collision with head of snake
    for segment in snake.segments[1:]:
       if snake.head.distance(segment)< 10:
           scoreboard.reset_score()
           snake.reset_snake()

screen.exitonclick()


# My method
# if snake.head.position() == snake.segments.position:
#     game_is_on = False
#     winsound.PlaySound(GAME_OVER_SOUND, winsound.SND_ASYNC)
#     scoreboard.game_over()