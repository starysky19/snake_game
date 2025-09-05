from turtle import Turtle
ALIGNMENT = "center"
FONT = ("Courier", 24, "normal")

class ScoreBoard(Turtle):

    def __init__(self):
        """initialization function"""
        super().__init__()
        self.color("white")
        self.hideturtle()
        self.penup()
        self.goto(0, 265)
        self.score = 0
        with open("data.txt") as high_score_file:
            self.high_score = int(high_score_file.read())
        self.update_scoreboard()

    def update_scoreboard(self):
        """updates the score on scoreboard"""
        self.clear()
        self.write(f"Score: {self.score}  High Score : {self.high_score}", align= ALIGNMENT, font= FONT )

    def reset_score(self):
        """when new game starts resets the score value and updates the previous high score"""
        if self.score > self.high_score:
            self.high_score = self.score
            with open("data.txt", mode = "w") as high_score_file:
                high_score_file.write(f"{self.high_score}")

        self.score = 0
        self.update_scoreboard()

    def increase_score(self):
        """increases the score each time snake eats the food"""
        self.score += 1
        self.update_scoreboard()

    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER!! \n", align= ALIGNMENT, font= FONT )
