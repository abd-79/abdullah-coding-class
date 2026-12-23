# PART 1 - IMPORT ND SSCREEN SETUP
import turtle

paper = turtle.Screen()
paper.bgcolor("black")
paper.title("Neon Mandala")

# PART 2 - CREAT THE TURTLE PEN
pen = turtle.Turtle()
pen.speed("fastest") # skips the slow animation so it draws instantly
pen.hideturtle() # hides the arrow shape  - -  only the art is visible

# PART 3 - OUTER COLOR SPIRAL (MOVEMENT + LOOPS + COLOR)
colors = ["red", "orange", "yellow", "lime", "cyan", "violet", "pink", "white"]

for i in range(80):
    pen.color(colors[i % len(colors)]) # cycles through the color list endlessly 
    pen.width(2)
    pen.forward(i * 2)
    pen.right(91) # turns it 91 degree extra creates the spiral drift

# PART 4 - PEN CONTROL: MOVE TO CENTER AND DRAWA FILLED STAR 
pen.penup()
pen.goto(0, -60)
pen.setheading(90)
pen.pendown()
pen.color("red", "yellow")
pen.begin_fill() # fills the shape with the chosen color

for i in range(5):
    pen.forward(130)
    pen.right(144)

pen.end_fill()

# KEEP WINDOW OPEN
turtle.done()