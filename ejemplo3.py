import cv2
from dataclasses import dataclass

@dataclass
class Frame:
    x1: int
    y1: int
    x2: int
    y2: int

Correr = [Frame(6, 14, 34, 67),
          Frame(57, 14, 83, 67),
          Frame(104, 14, 128, 67)]

def pegar(fondo, objeto, x , y):
   try:
       fondo[y:y+objeto.shape[0], x:x+objeto.shape[1]] = objeto
   except:
       return

def crop(img_inic, x1, y1, x2, y2):
    try:
        return img_inic[x1:y1, x2:y2] # Slicing to crop the image
    except:
        return
    
def special_paste(fondo, objeto, x , y):
    try:
        for i in range(objeto.shape[0]):
            for j in range(objeto.shape[1]):
                pixel_B = objeto[i][j][0]
                pixel_G = objeto[i][j][1]
                pixel_R = objeto[i][j][2]
                if( pixel_G < 200 ):
                    fondo[i+y][j+x][0] = objeto[i][j][0]
                    fondo[i+y][j+x][1] = objeto[i][j][1]
                    fondo[i+y][j+x][2] = objeto[i][j][2]
    except:
        return
    
personaje = cv2.imread('DoubleDragon2.jpg')

offset = 0
index = 0

while True:                 # loop principal
    offset = offset + 5     # incremento el offset para mover la imagen
    if offset > 400:
        offset = 0
    
    index = index + 1
    if index > 2:
        index = 0

    fondo = cv2.imread('fondo2.jpg')

    special_paste(fondo, crop(personaje, Correr[index].y1, Correr[index].y2, Correr[index].x1, Correr[index].x2), 10 + offset, 200)

    cv2.imshow('DD', fondo)

    cv2.waitKey(40)         # 40ms = 1 / 25Hz => 25 cuadros por segundo





  
