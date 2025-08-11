import cv2
import keyboard  # using module keyboard
import time

class Object():
    x_offset = 50
    y_offset = 50
    direccion = 1

    imagen = 0

    def __init__(self, fileImage, x, y):
        self.imagen = cv2.imread(fileImage)
        self.x_offset = x
        self.y_offset = y

    def move(self, direccion, mov):
        direccion = direccion % 365 

        if(direccion > 315 or direccion < 45):
            self.x_offset = self.x_offset + mov

        if(direccion > 135 and direccion < 235):
            self.x_offset = self.x_offset - mov

        if(direccion > 45 and direccion < 135):
            self.y_offset = self.y_offset + mov

        if(direccion > 235 and direccion < 315):
            self.y_offset = self.y_offset - mov

    def getPositionX(self):
        return self.x_offset

    def getPositionY(self):
        return self.y_offset
