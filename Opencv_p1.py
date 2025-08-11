import cv2
import keyboard  # using module keyboard
from base import Base

from objeto import Object

direccion_nube = 1
divisor = 0

fondo = Base('fondo.jpg')
mario = Object('mario.jpg', 50, 150)
nube = Object('nube.jpg', 50, 50)

fondo.pegar(mario)
fondo.pegar(nube)

cv2.imshow('dst',fondo.getImage())

while True:  # loop principal
    if keyboard.is_pressed('d'):  
        mario.move(0, 5)

    if keyboard.is_pressed('a'):
        mario.move(180, 5)

    if keyboard.is_pressed('w'): 
        mario.move(270, 5)
    
    if keyboard.is_pressed('s'):
        mario.move(90, 5)

    if keyboard.is_pressed('q'):
        break

    divisor = divisor + 1
    if divisor == 2:
        divisor = 0
        if direccion_nube == 1:
            nube.move(0, 5)
            if nube.getPositionX() > 100:
                direccion_nube = 0
        else:
            nube.move(180, 5)
            if nube.getPositionX() < 1:
                direccion_nube = 1
        
    fondo.pegar(mario)
    fondo.pegar(nube)

    cv2.imshow('dst', fondo.getImage())

    fondo.reset()

    cv2.waitKey(40)      # 40ms = 1 / 25Hz => 25 cuadros por segundo


cv2.destroyAllWindows()