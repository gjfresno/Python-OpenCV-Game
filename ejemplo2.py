import cv2

def pegar(fondo, objeto, x , y):
   try:
       fondo[y:y+objeto.shape[0], x:x+objeto.shape[1]] = objeto
   except:
       return

personaje = cv2.imread('mario.jpg')

offset = 0

while True:                 # loop principal
    offset = offset + 5     # incremento el offset para mover la imagen

    fondo = cv2.imread('fondo.jpg')

    pegar(fondo, personaje, 10 + offset, 10)

    cv2.imshow('Mario', fondo)

    cv2.waitKey(40)         # 40ms = 1 / 25Hz => 25 cuadros por segundo
  
