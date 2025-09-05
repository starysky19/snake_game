from turtle import Turtle

STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 20
UP =90
DOWN = 270
LEFT = 180
RIGHT = 0

class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]

    def create_snake(self):
        """Creates the snake"""
        for position in STARTING_POSITIONS:
            self.add_segment(position)

    def add_segment(self,position):
        """Adds new segment to the snake"""
        new_segment = Turtle("square")
        new_segment.color("white")
        new_segment.penup()
        new_segment.goto(position)
        self.segments.append(new_segment)

    def reset_snake(self):
        """When game over resets the size of the snake"""
        for seg in self.segments:
            seg.goto(1000,1000)
        self.segments.clear()
        self.create_snake()
        self.head = self.segments[0]

    def extend(self):
        """When a point is scored extends the snake body by adding the segment at the end"""
        self.add_segment(self.segments[-1].position())

    def move(self):
        """Moves the snake forward when no instruction given"""
        for seg_num in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg_num - 1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)
        self.head.forward(MOVE_DISTANCE)

    def up(self):
        """Moves the snake UP """
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def circle(self):  ### move in clockwise direction
        self.head.setheading(360)


    def down(self):
        """Moves the snake DOWN """
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def left(self):
        """Moves the snake LEFT """
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        """Moves the snake RIGHT """
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)
