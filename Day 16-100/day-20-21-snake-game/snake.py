from turtle import Turtle

STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]
STEP_SIZE = 20
RIGHT = 0
UP = 90
LEFT = 180
DOWN = 270

class Snake:
    segments = []

    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]

    def create_snake(self):
        for position in STARTING_POSITIONS:
            self.add_segment(position)

    def add_segment(self, position):
        new_segment = Turtle("square")
        new_segment.color("white")
        new_segment.penup()
        new_segment.goto(position)
        self.segments.append(new_segment)

    def extend_tail(self):
        self.add_segment(self.segments[-1].position())


    def move(self):
        for seg_ind in range(len(self.segments) - 1, 0, -1):
            new_x, new_y = self.segments[seg_ind - 1].pos()
            self.segments[seg_ind].goto(new_x, new_y)
        self.head.forward(STEP_SIZE)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)