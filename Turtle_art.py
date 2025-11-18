import turtle
import random

class Shapes:
    def __init__(self):
        self.num_sides = None
        self.size = random.randint(50, 150)
        self.orientation = random.randint(0, 90)
        self.location = [random.randint(-300, 300), random.randint(-200, 200)]
        self.color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        self.border_size = random.randint(1, 10)

    def draw_polygon(self):
        turtle.penup()
        turtle.goto(self.location[0], self.location[1])
        turtle.setheading(self.orientation)
        turtle.color(self.color)
        turtle.pensize(self.border_size)
        turtle.pendown()
        for _ in range(self.num_sides):
            turtle.forward(self.size)
            turtle.left(360/self.num_sides)
        turtle.penup()

    def smaller_polygon(self):
        reduction_ratio = 0.618
        turtle.penup()
        turtle.forward(self.size*(1-reduction_ratio)/2)
        turtle.left(90)
        turtle.forward(self.size*(1-reduction_ratio)/2)
        turtle.right(90)
        self.location[0] = turtle.pos()[0]
        self.location[1] = turtle.pos()[1]
        self.size *= reduction_ratio

class Triangle(Shapes):
    def __init__(self):
        super().__init__()
        self.num_sides = 3

class Square(Shapes):
    def __init__(self):
        super().__init__()
        self.num_sides = 4

class Pentagon(Shapes):
    def __init__(self):
        super().__init__()
        self.num_sides = 5

class Art:
    def __init__(self):
        self.choice = int(input("Which art do you want to generate? Enter a number between 1 to 9 inclusive: "))

    def draw(self):
        if self.choice == 1:
            for _ in range(30):
                S = Triangle()
                S.draw_polygon()
                
        elif self.choice == 2:
            for _ in range(30):
                S = Square()
                S.draw_polygon()

        elif self.choice == 3:
            for _ in range(30):
                S = Pentagon()
                S.draw_polygon()

        elif self.choice == 4:
            for i in range(30):
                if i % 3 == 0:
                    S = Triangle()
                elif i % 3 == 1:
                    S = Square()
                else:
                    S = Pentagon()
                S.draw_polygon()

        elif self.choice == 5:
            for _ in range(30):
                S = Triangle()
                for _ in range(3): 
                    S.draw_polygon()
                    S.smaller_polygon()

        elif self.choice == 6:
            for _ in range(30):
                S = Square()
                for _ in range(3): 
                    S.draw_polygon()
                    S.smaller_polygon()

        elif self.choice == 7:
            for _ in range(30):
                S = Pentagon()
                for _ in range(3): 
                    S.draw_polygon()
                    S.smaller_polygon()

        elif self.choice == 8:
            for i in range(30):
                if i % 3 == 0:
                    S = Triangle()
                elif i % 3 == 1:
                    S = Square()
                else:
                    S = Pentagon()
                for _ in range(3): 
                    S.draw_polygon()
                    S.smaller_polygon()

        elif self.choice == 9:
            for i in range(30):
                if i % 3 == 0:
                    S = Triangle()
                elif i % 3 == 1:
                    S = Square()
                else:
                    S = Pentagon()
                smaller = random.choice([True, False])
                if smaller:
                    for _ in range(3): 
                        S.draw_polygon()
                        S.smaller_polygon()
                else:
                    S.draw_polygon()

art = Art()
turtle.speed(0)
turtle.bgcolor('black')
turtle.tracer(0)
turtle.colormode(255)
art.draw()
turtle.done()