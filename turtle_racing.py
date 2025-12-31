# Turtle Module
import turtle, random

WIDTH = 600
HEIGHT = 400
COLORS = ['red', 'blue', 'light blue', 'brown', 'purple', 'pink', 'yellow', 'orange', 'green']



def number_of_turtles():
    while True:
        number = input("\nEnter a number of turtles (2-10): ")
        if number.isdigit():
            number = int(number)
        else:
            print("Enter a valid number...Try again")
            continue

        if 2<=number<=10:
            return number
        else:
            print("Not in range 2-10...Try again!")
            continue


def create_turtles(colors):
    turtles = []
    spacingx = WIDTH // (len(colors) + 1)
    for i, color in enumerate(colors):
        racer = turtle.Turtle() # Making an object from Turtle
        racer.color(color) # Setting a color
        racer.shape('turtle') # Changing from default shape (Traingle) into 'turtle' shape
        racer.left(90) # Turn 90 degree
        racer.penup() # Remove the pen, don't type or draw while moving
        racer.setpos(-WIDTH//2+(i+1)*spacingx, -HEIGHT//2+20) # Go to that position. I use goto() for that as well.
        racer.pendown() # Now, start typing
        turtles.append(racer)

    return turtles

def race(colors):
    turtles = create_turtles(colors)
    while True:
        for racer in turtles:
            distance = random.randrange(1,20) # Choose a num between 1 and 20, not 1 and 20
            racer.forward(distance) # Move forward, or move these steps (distance)

            x, y = racer.pos()
            if y >= HEIGHT//2-10:
                return colors[turtles.index(racer)]

racers = number_of_turtles()

screen = turtle.Screen() # Creating my screen object
screen.setup(WIDTH, HEIGHT) # window size: 600x400 pixels
screen.bgcolor('black') # bgcolor = background color.
screen.title("Turtle Racing") # Title

random.shuffle(COLORS)
colors = COLORS[:racers]

winner = race(colors)


            
def display_winner(turtle_name):
    from tkinter import messagebox 
    messagebox.showinfo("Winner", f"{turtle_name.capitalize()} Turtle is the winner!") # For displaying any messages (displaying the winner)
display_winner(winner)

# display_winner(turtle1())

turtle.done()

