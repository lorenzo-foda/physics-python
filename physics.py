welcome = "hello"
print(welcome)

import pygame as pg
import sys

pg.init()

screen = pg.display.set_mode((840, 640))

bigpoo = pg.image.load('finger.jpg').convert()

running = True
x = 0
clock = pg.time.Clock()

while running:
    screen.blit(bigpoo, (x, 30))

    x += 1

    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    pg.display.flip()

    clock.tick(60)


pg.quit()
