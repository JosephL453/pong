from tkinter import *
import random
from tkinter import messagebox

window = Tk()
window.title("Ping Pong")
window.geometry("800x600")

canvasWidth = 600
canvasHeight = 500

canvas = Canvas(window, width = canvasWidth, height = canvasHeight, bg = "black")
canvas.pack(expand = YES)

leftPaddleScore = 0
rightPaddleScore = 0

score = canvas.create_text(300,20, font = ("courier", 20), text = "0:0", fill = "blue")
canvas.create_line(canvasWidth/2,0,canvasWidth/2,canvasHeight, fill = "white")

paddleWidth = 15
paddleHeight = 80

class Paddle():
    def __init__(self, canvas, color, x, y, up_key, down_key):
        self.canvas = canvas
        self.rect = canvas.create_rectangle(x,y,x+paddleWidth,y+paddleHeight, fill = color)
        self.ySpeed = 0
        self.canvas.bind_all(up_key, self.move_up)
        self.canvas.bind_all(down_key, self.move_down)

    def move_up(self, event):
        self.ySpeed = -5

    def move_down(self, event):
        self.ySpeed = 5

    def draw(self):
        self.canvas.move(self.rect, 0, self.ySpeed)
        pos = self.canvas.coords(self.rect)

        if pos[1] <= 0:
            self.ySpeed = 0
        elif pos[3] >= 500:
            self.ySpeed = 0

leftPaddle = Paddle(canvas,"orange",10,250-7.5,"<KeyPress-w>","<KeyPress-s>")
rightPaddle = Paddle(canvas,"blue",577,250-7.5,"<KeyPress-Up>","<KeyPress-Down>")

window.mainloop()
        
        










window.mainloop()