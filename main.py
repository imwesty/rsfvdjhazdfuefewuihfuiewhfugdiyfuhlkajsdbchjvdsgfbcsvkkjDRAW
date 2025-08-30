import pygame
import os

pygame.init()

WHITE = (255,255,255)
BLACK = (0,0,0)
RED = (247, 87, 87)
BLUE = (87, 135, 247)
GREEN = (62, 222, 113)
YELLOW = (255, 247, 105)
PINK = (255, 163, 249)
PURPLE = (193, 145, 230)
BROWN = (150, 114, 45)
ORANGE = (250, 192, 82)
GRAY = (125, 124, 122)

COLORS = [WHITE, BLACK, RED, BLUE, GREEN, YELLOW, PINK, PURPLE, BROWN, ORANGE, GRAY]

COLOR_NAMES = {
    (255,255,255): "WHITE",
    (0,0,0): "BLACK",
    (247, 87, 87): "RED",
    (87, 135, 247): "BLUE",
    (62, 222, 113): "GREEN",
    (255, 247, 105): "YELLOW", 
    (255, 163, 249): "PINK",
    (193, 145, 230): "PURPLE",
    (150, 114, 45): "BROWN",
    (250, 192, 82): "ORANGE",
    (125, 124, 122): "GRAY",
}
brushSize = 5
currentColor = BLACK
lastPos = None
drawing = False

font = pygame.font.SysFont('Arial', 28)
WIDTH = 1000
HEIGHT = 1000
saveButton = pygame.Rect(WIDTH-200, 30, 150, 55)

screen = pygame.display.set_mode((WIDTH,HEIGHT))

canvas = pygame.Surface((WIDTH,HEIGHT))
canvas.fill(WHITE)

def saveImage():
    if not os.path.exists("SavedDrawings"):
        os.makedirs("SavedDrawings")

    timestamp = pygame.time.get_ticks()
    fileName = f"SavedDrawings/drawing_{timestamp}.png"
    pygame.image.save(canvas, fileName)
colorTextScreen = None
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and brushSize<50:
                brushSize += 1
            elif event.key == pygame.K_DOWN and brushSize>1:
                brushSize -= 1
            elif event.key == pygame.K_e:
                currentColor = WHITE
                colorTextScreen = None            
            elif pygame.K_0 <= event.key <= pygame.K_9:
                index = event.key - pygame.K_1
                if index < len(COLORS):
                    currentColor = COLORS[index]
                    colorTextScreen = None
            elif event.key == pygame.K_MINUS:
                currentColor = COLORS[-2]
            elif event.key == pygame.K_c:
                canvas.fill(WHITE)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                drawing = True
                if saveButton.collidepoint(pygame.mouse.get_pos()):
                    saveImage()
                
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                drawing = False
                lastPos = None

    if not colorTextScreen:
        colorTextScreen = COLOR_NAMES[currentColor]

    buttons = pygame.mouse.get_pressed()
    if drawing:
        currentPosition = pygame.mouse.get_pos()
        if lastPos:
            pygame.draw.line(canvas, currentColor, lastPos, currentPosition, brushSize)
        lastPos = currentPosition
    colorText = font.render(f"color: {colorTextScreen}",True, BLACK)
    brushSizeText = font.render(f"brush size: {brushSize}", True, BLACK)

    brushSizeInstruction = font.render("change size: ↑/↓   erase: E  change color: 0-9 and -   clear: C", True, BLACK)
    screen.blit(canvas,(0,0))
    screen.blit(colorText,(5,5))
    screen.blit(brushSizeText,(350,5))
    screen.blit(brushSizeInstruction,(5,40))

    pygame.draw.rect(screen, GREEN, saveButton)
    saveText = font.render("save .png", True, BLACK)
    screen.blit(saveText,(saveButton.x+10, saveButton.y+10))
    pygame.display.flip()

pygame.quit()