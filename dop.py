import turtle

# Setup layar
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Hati Cantik ❤️")
screen.setup(800, 600)

# Buat pen
pen = turtle.Turtle()
pen.speed(5)
pen.color("red")
pen.fillcolor("red")
pen.pensize(5)

# Gambar hati
pen.begin_fill()
pen.left(140)
pen.forward(200)
pen.circle(-90, 200)
pen.left(120)
pen.circle(-90, 200)
pen.forward(200)
pen.end_fill()

# Tulisan
pen.up()
pen.goto(0, -80)
pen.color("white")
pen.write("minimal mandi!", align="center", font=("Arial", 24, "bold"))
pen.hideturtle()

screen.exitonclick()