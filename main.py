import turtle
import random
import time

# Screen setup
wn = turtle.Screen()
wn.title("Catch the Falling Objects")
wn.bgcolor("white")
wn.setup(width=500, height=600)
wn.tracer(0)  # Turn off automatic screen updates
# Basket setup
basket = turtle.Turtle()
basket.shape("square")
basket.shapesize(stretch_wid=1, stretch_len=5)  # Make it rectangle
basket.color("blue")
basket.penup()
basket.goto(0, -250)  # Start near bottom
# Falling object
obj = turtle.Turtle()
obj.shape("circle")
obj.color("red")
obj.penup()
obj.goto(random.randint(-230, 230), 250)  # Start at top
obj.speed(0)
basket_speed = 20

def move_left():
    x = basket.xcor()
    x -= basket_speed
    if x < -230:
        x = -230
    basket.setx(x)

def move_right():
    x = basket.xcor()
    x += basket_speed
    if x > 230:
        x = 230
    basket.setx(x)

# Keyboard bindings
wn.listen()
wn.onkeypress(move_left, "Left")
wn.onkeypress(move_right, "Right")

score = 0

while True:
    wn.update()  # Refresh screen
    time.sleep(0.02)  # Control speed

    # Move object down
    y = obj.ycor()
    y -= 5
    obj.sety(y)

    # Check if object hits basket
    if obj.distance(basket) < 40:
        score += 1
        print("Score:", score)
        obj.goto(random.randint(-230, 230), 250)  # Reset to top

    # Reset object if it falls off screen
    if obj.ycor() < -300:
        obj.goto(random.randint(-230, 230), 250)
