from pico2d import *
import math
open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')

x = 400
y = 90
X = 400
Y = 90
shape = 0
r = 0
while(True):
    clear_canvas_now()
    grass.draw_now(400, 30)
    character.draw_now(x, y)
    if(shape==0):
        if (x<780) and (y==90):
            x+=10
            delay(0.01)
            if(x==400):
                shape = 1
        elif (x==780) and (y<560):
            y+=10
            delay(0.01)
        elif (y==560) and (x>20):
            x-=10
            delay(0.01)
        elif (x==20) and (y>90):
            y-=10
            delay(0.01)
    elif(shape == 1):
        for degree in range(-90, 270, 5):
            x = X + 250 * math.cos(math.radians(degree))
            y = Y + 250 * math.sin(math.radians(degree))+250
            clear_canvas_now()
            grass.draw_now(400, 30)
            character.draw_now(x, y)
            delay(0.01)
        break

close_canvas()
