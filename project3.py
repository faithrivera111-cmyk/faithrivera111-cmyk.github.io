'''
Faith Rivera
This scene depicts a simple neighborhood with houses, a sun, and a fence.

'''


# loads the Turtle graphics module, which is a built-in library in Python
import turtle
import math

def setup_turtle():
    """Initialize turtle with standard settings"""
    t = turtle.Turtle()
    t.speed(0)  # Fastest speed
    screen = turtle.Screen()
    screen.title("Turtle Graphics Assignment")
    return t, screen

def draw_rectangle(t, width, height, fill_color=None):
    """Draw a rectangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)
    if fill_color:
        t.end_fill()

def draw_square(t, size, fill_color=None):
    """Draw a square with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.right(90)
    if fill_color:
        t.end_fill()

def draw_triangle(t, size, fill_color=None):
    """Draw an equilateral triangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(3):
        t.forward(size)
        t.left(120)
    if fill_color:
        t.end_fill()

def draw_circle(t, radius, fill_color=None):
    """Draw a circle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    t.circle(radius)
    if fill_color:
        t.end_fill()

def draw_polygon(t, sides, size, fill_color=None):
    """Draw a regular polygon with given number of sides"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    angle = 360 / sides
    for _ in range(sides):
        t.forward(size)
        t.right(angle)
    if fill_color:
        t.end_fill()

def draw_curve(t, length, curve_factor, segments=10, fill_color=None):
    """
    Draw a curved line using small line segments
    
    Parameters:
    - t: turtle object
    - length: total length of the curve
    - curve_factor: positive for upward curve, negative for downward curve
    - segments: number of segments (higher = smoother curve)
    - fill_color: optional color to fill if creating a closed shape
    """
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
        
    segment_length = length / segments
    # Save the original heading
    original_heading = t.heading()
    
    for i in range(segments):
        # Calculate the angle for this segment
        angle = curve_factor * math.sin(math.pi * i / segments)
        t.right(angle)
        t.forward(segment_length)
        t.left(angle)  # Reset the angle for the next segment
    
    # Reset to original heading
    t.setheading(original_heading)
    
    if fill_color:
        t.end_fill()
        
def jump_to(t, x, y):
    """Move turtle without drawing"""
    t.penup()
    t.goto(x, y)
    t.pendown()


#YOU MUST add function calls in this draw_scence function defintion
# to create your scence (No statements outside of function definiions)
def draw_scene(t):
    """Draw a colorful scene with various shapes"""
    screen = t.getscreen() #setting background color
    screen.bgcolor("skyblue")

    #creating a generalized function to draw a house
    def draw_house(x, y, body_color, roof_color):
        jump_to(t, x, y)
        draw_square(t, 100, fill_color=body_color) #body of the house
        draw_triangle(t, 100, fill_color=roof_color) #roof of the house
        jump_to(t, x + 15, y - 20)
        draw_rectangle(t, 20, 40, fill_color="white") #left window
        jump_to(t, x + 60, y - 20)
        draw_rectangle(t, 20, 40, fill_color="white") #right window

    #creating a generalized function to draw a tree
    def draw_tree(x, y, trunk_color, leaves_color):   
        jump_to(t, x, y)
        draw_rectangle(t, 20, 30, fill_color=trunk_color) #tree trunk
        jump_to(t, x - 15, y)
        draw_triangle(t, 50, fill_color=leaves_color) # bottom tree leaves
        jump_to(t, x - 15, y + 30)
        draw_triangle(t, 50, fill_color=leaves_color) #top tree leaves

    #creating a generalized function to draw a fence
    def draw_fence(x, y, length, height, fill_color):
        jump_to(t, x, y)
        draw_rectangle(t, length, height, fill_color=fill_color) #fence base
        #draw two rectangles at the ends
        jump_to(t, x, y)
        draw_rectangle(t, 10, height * 2, fill_color=fill_color) #left post
        jump_to(t, x + length - 10, y)
        draw_rectangle(t, 10, height * 2, fill_color=fill_color) #right post

    #creating a generalized function to draw the sun
    def draw_sun(x, y, radius, fill_color):
        jump_to(t, x, y)
        draw_circle(t, radius, fill_color=fill_color) #sun
   
    #drawing a sun
    draw_sun(150, 150, 22, fill_color="gold") 

    #drawing houses in the neighborhood
    draw_house(-250, 0, "lightpink", "orchid")
    draw_house(-100, 0, "lightblue", "darkcyan")
    draw_house(50, 0, "moccasin", "orange")
    draw_house(200, 0, "plum", "purple")

    #draw a fence
    draw_fence(-300, -80, 650, 20, "white")

    #draw trees to the left of the leftmost house
    draw_tree(-300, 0, "sienna", "darkgreen")
    draw_tree(-360, 20, "saddlebrown", "darkolivegreen")

    #draw trees scattered below the houses
    draw_tree(-180, -200, "saddlebrown", "darkgreen")
    draw_tree(50, -150, "sienna", "darkolivegreen")
    draw_tree(230, -200, "saddlebrown", "darkgreen")
    draw_tree(300, -100, "sienna", "darkgreen")

def main():
    t, screen = setup_turtle()
    draw_scene(t)
    screen.mainloop()

# if this script is executed, call the main() function
# meaning when is file is run directly
if __name__ == "__main__":
    main()

