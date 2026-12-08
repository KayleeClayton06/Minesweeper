import pygame
import os
import random
from time import sleep
pygame.mixer.init()
import sys

class Tile():
    def __init__(self, hasBomb):
        self.hasBomb = hasBomb
        self.clicked = False
        self.flagged = False

    def getHasBomb(self):
        return self.hasBomb

    def getClicked(self):
        return self.clicked

    def getFlagged(self):
        return self.flagged

    def setNeighbors(self, neighbors):
        self.neighbors = neighbors
        self.setNumAround()

    def setNumAround(self):
        self.numAround = 0
        for tile in self.neighbors:
            if (tile.getHasBomb()):
                self.numAround += 1

    def getNumAround(self):
        return self.numAround

    def toggleFlag(self):
        sound = pygame.mixer.Sound("Flag.wav")
        sound.play()
        self.flagged = not self.flagged

    def click(self):
        self.clicked = True

    def getNeighbors(self):
        return self.neighbors


class Board():
    def __init__(self, size, prob):
        self.size = size
        self.lost = False
        self.won = False
        self.numClicked = 0
        self.numNonBombs = 0
        self.prob = prob
        self.setBoard()

    def getLost(self):
        return self.lost

    def getWon(self):
        return self.numNonBombs == self.numClicked
    
    def setBoard(self):
        self.board = []
        for row in range(self.size[0]):
            row = []
            for col in range(self.size[1]):
                hasBomb = random.random() < self.prob
                if (not hasBomb):
                    self.numNonBombs += 1
                tile = Tile(hasBomb)
                row.append(tile)
            self.board.append(row)
        self.setNeighbors()

    def setNeighbors(self):
        for row in range(self.size[0]):
            for col in range(self.size[1]):
                tile = self.getTile((row, col))
                neighbors = self.getListOfNeighbors((row, col))
                tile.setNeighbors(neighbors)

    def getListOfNeighbors(self, index):
        neighbors = []
        for row in range(index[0] - 1, index[0] + 2):
            for col in range(index[1] - 1, index[1] + 2):
                outOfBounds = row < 0 or row >= self.size[0] or col < 0 or col >= self.size[1]
                same = row == index[0] and col == index[1]
                if (same or outOfBounds):
                    continue
                neighbors.append(self.getTile((row, col)))
        return neighbors
            
    def getSize(self):
        return self.size

    def getTile(self, index):
        return self.board[index[0]][index[1]]

    def handleClick(self, tile, flag):
        if (tile.getClicked() or (not flag and tile.getFlagged())):
            return
        if (flag):
            tile.toggleFlag()
            return
        tile.click()
        clickSound = pygame.mixer.Sound("Click.wav")
        clickSound.play()
        if (tile.getHasBomb()):
            self.lost = True
            return
        self.numClicked += 1
        if (tile.getNumAround() != 0):
            return
        for neighbor in tile.getNeighbors():
            if (not neighbor.getHasBomb() and not neighbor.getClicked()):
                self.handleClick(neighbor, False)

class Game():
    def __init__(self, board, screenSize, gameState):
        self.board = board
        self.screenSize = screenSize
        self.tileSize = self.screenSize[0] // self.board.getSize()[1], self.screenSize[1] // self.board.getSize()[0]
        self.loadimages()
        self.gameState = gameState

    def restartGame(self):
        size = (9, 9)
        gameState = "playing"
        prob = 0.15
        board = Board(size, prob)
        screenSize = (800, 800)
        game = Game(board, screenSize, gameState)
        game.run(gameState)

    def run(self, gameState):
        pygame.init
        self.screen = pygame.display.set_mode(self.screenSize)
        running = True
        while running:
            self.drawScreen(gameState)
            for event in pygame.event.get():
                if (event.type == pygame.KEYDOWN):
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_SPACE:
                            gameState = "playing"
                            pygame.display.flip()
                            break
                if (event.type == pygame.QUIT):
                    pygame.quit()
                    sys.exit()
                if (event.type == pygame.KEYDOWN):
                    if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                        self.restartGame()
                    if event.key == pygame.K_ESCAPE:
                        running = False
                        pygame.quit()
                        sys.exit()
                if (event.type == pygame.MOUSEBUTTONDOWN):
                    position = pygame.mouse.get_pos()
                    rightClick = pygame.mouse.get_pressed()[2]
                    self.handleClick(position, rightClick)
            self.draw()
            pygame.display.flip()
            if (self.board.getLost()):
                gameState = "lose"
                sound = pygame.mixer.Sound("Bomb.wav")
                sound.play()
                self.drawScreen(gameState)
                if not (pygame.K_RETURN, pygame.K_KP_ENTER):
                    running = False
                    pygame.quit()
                    sys.exit()
            if (self.board.getWon()):
                gameState = "win"
                sound = pygame.mixer.Sound("Win.wav")
                sound.play()
                self.drawScreen(gameState)
                if not (pygame.K_RETURN, pygame.K_KP_ENTER):
                    running = False
                    pygame.quit()
                    sys.exit()
            


    def drawScreen(self, gameState):
        if gameState == "open":
            loadImage = pygame.image.load(r"images/" + "Open.png").convert_alpha()
        if gameState == "win":
            loadImage = pygame.image.load(r"images/" + "YouWin.png").convert_alpha()
        if gameState == "lose":
            loadImage = pygame.image.load(r"images/" + "YouLose.png").convert_alpha()
        if not gameState == "playing":
            newImage = pygame.transform.scale(loadImage, self.screenSize)
            self.screen.blit(newImage, (0, 0))
            pygame.display.flip()
            sleep(5)
        if gameState == "playing":
            pass

    def draw(self):
        topLeft = (0, 0)
        for row in range(self.board.getSize()[0]):
            for col in range(self.board.getSize()[1]):
                tile = self.board.getTile((row, col))
                image = self.getImage(tile)
                self.screen.blit(image, topLeft)
                topLeft = topLeft[0] + self.tileSize[0], topLeft[1]
            topLeft = 0, topLeft[1] + self.tileSize[1]

    def loadimages(self):
        self.images = {}
        for fileName in os.listdir("images"):
            if (not fileName.endswith(".png")):
                continue
            image = pygame.image.load(r"images/" + fileName)
            image = pygame.transform.scale(image, self.tileSize)
            self.images[fileName.split(".")[0]] = image

    def getImage(self, tile):
        string = None
        if (tile.getClicked()):
            string = "TileExploded" if tile.getHasBomb() else str(tile.getNumAround())
        else:
            string = "TileFlag" if tile.getFlagged() else "BlankTile"
        return self.images[string]

    def handleClick(self, position, rightClick):
        if (self.board.getLost()):
            return
        index = position[1] // self.tileSize[1], position[0] // self.tileSize[0]
        tile = self.board.getTile(index)
        self.board.handleClick(tile, rightClick)

if __name__ == '__main__':
    size = (9, 9)
    gameState = "open"
    prob = 0.15
    board = Board(size, prob)
    screenSize = (800, 800)
    game = Game(board, screenSize, gameState)
    game.run(gameState)