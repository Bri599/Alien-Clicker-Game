import pgzrun
from random import randint
from pgzero.actor import Actor

TITLE="Clicker Game version 2"
WIDTH=600
HEIGHT=600

message=""
alien=Actor("alien")

def draw():
    screen.fill(color=(0,51,102))
    alien.draw()
    screen.draw.text(message, center=(550,550),fontsize=30)

def jump():
    alien.x=randint(50,WIDTH-50)
    alien.y=randint(50,WIDTH-50)

def on_mouse_down(pos):
    global message

    if alien.collidepoint(pos):
        message="WELL DONE!!!"
        jump()
    else:
        message="YOU MISSED, TRY AGAIN"
        jump()

    

jump()
pgzrun.go()
