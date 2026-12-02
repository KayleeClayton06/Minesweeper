import pygame
import os

class Board():
    def __init__(self, size):
        self.size = size
        self.setBoard()

    def setBoard(self):
        self.Board = []
        for row in range(self.size[0]):
            row = []
            for col in range(self.size[1]):
                tile = None
                row.append(tile)
            self.Board.append(row)

    def getSize(self):
        return self.size
