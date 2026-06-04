# Faith Rivera, 4/5/2025, Project 1
from turtle import *
#setting background color
bgcolor("lightblue")

#making a house

shape = "square" #setting shape to square
#setting conditional that makes the shape pink
if shape == "square":
    fillcolor("pink")
    begin_fill()
#drawing a square
for i in range(4):
    forward(100) #move forward by 100 units
    left(90) #turn left by 90 degrees
end_fill()

penup() #moving the turtle to a new spot
goto(0, 100)
pendown()

shape = "triangle" #setting shape to traingle 
#setting conditional that makes the shape brown
if shape == "triangle":
    fillcolor("brown")
    begin_fill()
#drawing a triangle
for i in range(3):
    forward(100) #move forward by 100 units
    angle = 60
    left(120)
end_fill()

#moving the turtle to a new spot
penup() 
goto(-100, 200)
pendown()

#making a sun

shape = "circle" #setting shape to circle
#setting conditional that makes the shape gold
if shape == "circle":
    fillcolor("gold")
    begin_fill()
#drawing a circle
circle(30)
end_fill()

#making the grass

penup() 
goto(-390, -150)
pendown()

fillcolor("green") #setting fill color to green
begin_fill()

for i in range(2):
    forward(800) #move forward by 800 units
    left(90) #turn left by 90 degrees
    forward(100) #move forward by 200 units
    left(90) #turn left by 90 degrees

end_fill()

#making second house
penup()
goto(150, 0)
pendown()

shape = "square" #setting shape to square
#setting conditional that makes the shape pink
if shape == "square":
    fillcolor("light yellow")
    begin_fill()
#drawing a square
for i in range(4):
    forward(100) #move forward by 100 units
    left(90) #turn left by 90 degrees
end_fill()

penup() #moving the turtle to a new spot
goto(150, 100)
pendown()

shape = "triangle" #setting shape to traingle 
#setting conditional that makes the shape brown
if shape == "triangle":
    fillcolor("turquoise")
    begin_fill()
#drawing a triangle
for i in range(3):
    forward(100) #move forward by 100 units
    angle = 60
    left(120)
end_fill()

done()