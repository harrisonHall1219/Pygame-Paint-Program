import pygame, sys
import time
import random

clock = pygame.time.Clock()

from pygame.locals import *
pygame.init()

pygame.display.set_caption('Bazinga!!')

pygame.font.init()

WHITE = (255, 255, 255)

my_font = pygame.font.SysFont('Comic Sans MS', 15, (255, 255, 255))
game_over = my_font.render('GAME OVER', False, WHITE)

YELLOW = (235,235,0)
GREEN = (0, 190, 65)
BLACK = (0,0,0)
RED = (240,0,15)
ORANGE = (255,165,0)
BLUE = (0,65,190)
PURPLE = (185,0,185)
PINK = (255, 105, 180)
BROWN = (150,75,0)
GRAY = (128, 128, 128)
color = RED

colorBlack = False

WINDOW_SIZE = (2000,800)

screen = pygame.display.set_mode(WINDOW_SIZE, pygame.RESIZABLE)

GAME_OVER = pygame.USEREVENT + 1
end_game = pygame.event.Event(GAME_OVER)

def rectForm(WINDOW_SIZE,WHITE):
    global redButtonRect
    redButtonRect = pygame.Rect((WINDOW_SIZE[0]-150),75*0,(100),(50))
    global orangeButtonRect
    orangeButtonRect = pygame.Rect((WINDOW_SIZE[0]-150),75*1,100,50)
    global yellowButtonRect
    yellowButtonRect = pygame.Rect((WINDOW_SIZE[0]-150),75*2,(100),(50))
    global greenButtonRect
    greenButtonRect = pygame.Rect((WINDOW_SIZE[0]-150),75*3,(100),(50))
    global blueButtonRect
    blueButtonRect = pygame.Rect((WINDOW_SIZE[0]-150),75*4,(100),(50))
    global purpleButtonRect
    purpleButtonRect = pygame.Rect((WINDOW_SIZE[0]-150),75*5,(100),(50))
    global pinkButtonRect
    pinkButtonRect = pygame.Rect((WINDOW_SIZE[0]-150),75*6,100,50)
    global brownButtonRect
    brownButtonRect = pygame.Rect((WINDOW_SIZE[0]-150),75*7,100,50)
    global grayButtonRect
    grayButtonRect = pygame.Rect((WINDOW_SIZE[0]-150),75*8,(100),(50))
    global blackButtonRect
    blackButtonRect = pygame.Rect((WINDOW_SIZE[0]-150),75*9,(100),(50))
    global eraserButtonRect
    eraserButtonRect = pygame.Rect((WINDOW_SIZE[0]-150),75*10,(100),(50))
    global resetButtonRect
    resetButtonRect = pygame.Rect(50,(WINDOW_SIZE[1]-60),(100),(50))
    global lineButtonRect
    lineButtonRect = pygame.Rect(200,(WINDOW_SIZE[1]-60),100,50)
    global circleButtonRect
    circleButtonRect = pygame.Rect(350,(WINDOW_SIZE[1]-60),100,50)
    global fullCircleButtonRect
    fullCircleButtonRect = pygame.Rect(500,(WINDOW_SIZE[1]-60),100,50)
    global rectangleButtonRect
    rectangleButtonRect = pygame.Rect(650,(WINDOW_SIZE[1]-60),100,50)
    global fullRectangleButtonRect
    fullRectangleButtonRect = pygame.Rect(800,(WINDOW_SIZE[1]-60),100,50)
    global sizeUpButtonRect
    sizeUpButtonRect = pygame.Rect((WINDOW_SIZE[0]-450),(WINDOW_SIZE[1]-60),50,50)
    global sizeDownButtonRect
    sizeDownButtonRect = pygame.Rect((WINDOW_SIZE[0]-300),(WINDOW_SIZE[1]-60),50,50)
    global fillButtonRect
    fillButtonRect = pygame.Rect((WINDOW_SIZE[0]-600),(WINDOW_SIZE[1]-60),100,50)

screen.fill(WHITE)

brushSize = 25

lineMode = False
line = 0

circleMode = False
fullCircleMode = False
circle = 0

rectMode = False
fullRectMode = False
rectangle = 0

eraserMode = False

layer0 = []
layer1 = []
layer2 = []
layer3 = []
layer4 = []
layer5 = []
layers = [layer0,layer1,layer2,layer3,layer4,layer5]
layerNames = ["a","Layer 1","Layer 2","Layer 3","Layer 4","Layer 5"]
currentLayer = 1

savedDrawing1 = []
savedDrawing2 = []
savedDrawing3 = []
savedDrawing4 = []

while True:
    rectForm(WINDOW_SIZE,WHITE)
    for a in layers:
        for col,x in a:
            pygame.draw.rect(screen,col,x)
    if brushSize < 1:
        brushSize = 1
    modes = [rectMode,fullRectMode,circleMode,fullCircleMode,lineMode]
    modeNames = ["Rectangle Tool","Full Rectangle Tool","Circle Tool", "Full Circle Tool", "Line Tool"]
    if currentLayer < len(layerNames):
        pygame.display.set_caption(layerNames[currentLayer])
    for x in range(len(modes)):
        if modes[x] == True:
            pygame.display.set_caption(modeNames[x])
    mousePosition = pygame.mouse.get_pos()
    brushRect = pygame.Rect((mousePosition),(brushSize,brushSize))
    mouseRect = pygame.Rect((mousePosition),(10,10))
    # screen.fill((146,244,255))
    pygame.draw.rect(screen,WHITE,((WINDOW_SIZE[0]-200),0,1500,1500))
    pygame.draw.rect(screen,WHITE,(0,(WINDOW_SIZE[1]-80),WINDOW_SIZE[0],1500))
    if color == WHITE:
        colorBlack = True
        color = BLACK 
    pygame.draw.rect(screen,RED, redButtonRect,border_radius=10)
    pygame.draw.rect(screen,ORANGE, orangeButtonRect,border_radius=10)
    pygame.draw.rect(screen,YELLOW, yellowButtonRect,border_radius=10)
    pygame.draw.rect(screen,GREEN, greenButtonRect,border_radius=10)
    pygame.draw.rect(screen,BLUE, blueButtonRect,border_radius=10)
    pygame.draw.rect(screen,PURPLE, purpleButtonRect,border_radius=10)
    pygame.draw.rect(screen,PINK, pinkButtonRect,border_radius=10)
    pygame.draw.rect(screen,BROWN, brownButtonRect,border_radius=10)
    pygame.draw.rect(screen,GRAY, grayButtonRect,border_radius=10)
    pygame.draw.rect(screen,BLACK,blackButtonRect,border_radius=10)

    pygame.draw.rect(screen,WHITE,eraserButtonRect)
    pygame.draw.rect(screen,BLACK,eraserButtonRect,1,border_radius=15)
    pygame.draw.rect(screen,BLACK,resetButtonRect,1,border_radius=10)

    pygame.draw.rect(screen,WHITE,lineButtonRect)
    pygame.draw.line(screen,color,(225,(WINDOW_SIZE[1]-20)),(275,(WINDOW_SIZE[1]-50)),10)
    pygame.draw.rect(screen,BLACK,lineButtonRect,1,border_radius=10)

    pygame.draw.rect(screen,WHITE,circleButtonRect)
    pygame.draw.circle(screen,color,(400,(WINDOW_SIZE[1]-35)),20,5)
    pygame.draw.rect(screen,BLACK,circleButtonRect,1,border_radius=10)

    pygame.draw.rect(screen,WHITE,fullCircleButtonRect)
    pygame.draw.circle(screen,color,(550,(WINDOW_SIZE[1]-35)),20,0)
    pygame.draw.rect(screen,BLACK,fullCircleButtonRect,1,border_radius=10)

    pygame.draw.line(screen,BLACK,((WINDOW_SIZE[0]-200),0),((WINDOW_SIZE[0]-200),(WINDOW_SIZE[1]-73)),15)
    pygame.draw.line(screen,BLACK,(0,(WINDOW_SIZE[1]-80)),((WINDOW_SIZE[0]-200),(WINDOW_SIZE[1]-80)),15)

    pygame.draw.rect(screen,WHITE,rectangleButtonRect)
    pygame.draw.rect(screen,color,(660,(WINDOW_SIZE[1]-50),80,30),4)
    pygame.draw.rect(screen,BLACK,rectangleButtonRect,1,border_radius=15)

    pygame.draw.rect(screen,WHITE,fullRectangleButtonRect)
    pygame.draw.rect(screen,color,(810,(WINDOW_SIZE[1]-50),80,30),0)
    pygame.draw.rect(screen,BLACK,fullRectangleButtonRect,1,border_radius=15)
    
    pygame.draw.rect(screen,color,fillButtonRect,border_radius=15)

    pygame.draw.rect(screen,BLACK,sizeUpButtonRect,1,border_radius=10)
    pygame.draw.rect(screen,BLACK,sizeDownButtonRect,1,border_radius=10)

    if colorBlack:
        colorBlack = False
        color = WHITE

    brush_size_show = my_font.render(('Brush Size:'+str(brushSize)), False, BLACK)
    screen.blit(brush_size_show,((WINDOW_SIZE[0]-400),(WINDOW_SIZE[1]-50)))
    
    for event in pygame.event.get():
        if event.type == QUIT:
            print('LEBRONNNNN')
            pygame.quit()
            sys.exit()
        if event.type == KEYDOWN:
            if event.key == K_RIGHT:
                print("yo")
            if event.key == K_DOWN and currentLayer > 1:
                currentLayer -= 1
            if event.key == K_UP and currentLayer < len(layers):
                currentLayer += 1
            if event.key == K_1 and len(savedDrawing1) == 0:
                savedDrawing1 += layers
                pygame.display.set_caption("Saved Drawing!")
                print("Saved Drawing1")
            if event.key == K_2 and len(savedDrawing2) == 0:
                savedDrawing2 += layers
                pygame.display.set_caption("Saved Drawing!")
                print("Saved Drawing2")
            if event.key == K_3 and len(savedDrawing3) == 0:
                savedDrawing3 += layers
                pygame.display.set_caption("Saved Drawing!")
                print("Saved Drawing3")
            if event.key == K_4 and len(savedDrawing4) == 0:
                savedDrawing4 += layers
                pygame.display.set_caption("Saved Drawing!")
                print("Saved Drawing4")
            if event.key == K_1 and len(savedDrawing1) > 0:
                print("Display Drawing")
                screen.fill((255,255,255))
                layers += savedDrawing1
            if event.key == K_2 and len(savedDrawing2) > 0:
                print("Display Drawing")
                screen.fill((255,255,255))
                layers += savedDrawing2
            if event.key == K_3 and len(savedDrawing3) > 0:
                print("Display Drawing")
                screen.fill((255,255,255))
                layers += savedDrawing3
            if event.key == K_4 and len(savedDrawing4) > 0:
                print("Display Drawing")
                screen.fill((255,255,255))
                layers += savedDrawing4
        if event.type == pygame.VIDEORESIZE:
            # Update screen dimensions when the window is resized
            WINDOW_SIZE = (event.w, event.h)
            screen = pygame.display.set_mode(WINDOW_SIZE, pygame.RESIZABLE)
            print(WINDOW_SIZE)
        if pygame.mouse.get_pressed()[0] and lineMode:
            try:
                if line == 1:
                    if mousePosition[0] < (WINDOW_SIZE[0]-200) and mousePosition[1] < (WINDOW_SIZE[1]-80):
                        lineStart = mousePosition
                        line += 1
                elif line == 2:
                    if mousePosition[0] < (WINDOW_SIZE[0]-200) and mousePosition[1] < (WINDOW_SIZE[1]-80):
                        lineEnd = mousePosition
                        line = 0
                        pygame.draw.line(screen,color,lineStart,lineEnd,brushSize)
                        lineMode = False
            except AttributeError:
                pass
        elif pygame.mouse.get_pressed()[0] and rectMode:
            try:
                if rectangle == 1:
                    if mousePosition[0] < (WINDOW_SIZE[0]-200) and mousePosition[1] < (WINDOW_SIZE[1]-80):
                        rectStart = mousePosition
                        rectangle += 1
                elif rectangle == 2:
                    if mousePosition[0] < (WINDOW_SIZE[0]-200) and mousePosition[1] < (WINDOW_SIZE[1]-80):
                        rectEnd = mousePosition
                        rectangle = 0
                        if rectStart[1] < rectEnd[1] and rectStart[0] > rectEnd[0]:
                            a = abs(rectStart[0] - rectEnd[0])
                            b = abs(rectStart[1] - rectEnd[1])
                            newRect = pygame.Rect(rectEnd[0],rectStart[0],a,b)
                            print("LBJ")
                        elif rectStart[1] < rectEnd[1]:
                            newRect = pygame.Rect(rectStart[0],rectStart[1],abs(rectStart[0] - rectEnd[0]),abs(rectStart[1] - rectEnd[1]))
                        elif rectStart[0] > rectEnd[0]:
                            newRect = pygame.Rect(rectEnd[0],rectEnd[1],abs(rectStart[0] - rectEnd[0]),abs(rectStart[1] - rectEnd[1]))
                        else:
                            newRect = pygame.Rect(rectStart[0],rectEnd[1],abs(rectStart[0] - rectEnd[0]),abs(rectStart[1] - rectEnd[1]))
                        if fullRectMode == True:
                            pygame.draw.rect(screen,color,newRect,0)
                        else:
                            pygame.draw.rect(screen,color,newRect,brushSize)
                        rectMode = False
                        fullRectMode = False
            except AttributeError:
                pass
        elif pygame.mouse.get_pressed()[0] and circleMode:
            try:
                if circle == 1:
                    if mousePosition[0] < (WINDOW_SIZE[0]-200) and mousePosition[1] < (WINDOW_SIZE[1]-80):
                        center = mousePosition
                        circle += 1
                elif circle == 2:
                    if mousePosition[0] < (WINDOW_SIZE[0]-200) and mousePosition[1] < (WINDOW_SIZE[1]-80):
                        radius1 = abs(mousePosition[0]-center[0])
                        radius2 = abs(mousePosition[1]-center[1])
                        radius = max(radius2,radius1)
                        circle = 0
                        if fullCircleMode == False:
                            pygame.draw.circle(screen,color,center,radius,brushSize)
                        else:
                            pygame.draw.circle(screen,color,center,radius,0)
                        circleMode = False
                        fullCircleMode = False
            except AttributeError:
                pass
        # elif pygame.mouse.get_pressed()[0] and eraserMode:
        #     for col,x in layers[currentLayer-1]:
        #         print(x,brushRect)
        #         print([col,x] in layers[currentLayer-1])
                # if brushRect.colliderect(x):
                #     print("YOOOOOOOOOOOOO")
                #     layers[currentLayer-1].remove([col,x])
                #     print("ok")
            # for y in range(len(layers[currentLayer-1])):
            #     if y >= len(layers[currentLayer-1]):
            #         y = len(layers[currentLayer-1])-10
            #     print(layers[currentLayer-1][y][1],mouseRect)
            #     print(y,len(layers[currentLayer-1]))
            #     if mouseRect.colliderect(layers[currentLayer-1][y][1]):
            #         print("hey")
            #         print("\n")*50
            #         layers[currentLayer-1].pop(y)
            #         break
        elif pygame.mouse.get_pressed()[0]:
            try:
                pygame.mouse.set_visible(False)
                # pygame.draw.rect(screen,color,brushRect)
                layers[currentLayer-1].append((color, brushRect))
            except AttributeError:
                pass
        else:
            pygame.mouse.set_visible(True)
                
        if event.type == GAME_OVER:
            print("L")
    
    if mouseRect.colliderect(redButtonRect) and pygame.mouse.get_pressed()[0]:
        color = RED
    if mouseRect.colliderect(orangeButtonRect) and pygame.mouse.get_pressed()[0]:
        color = ORANGE
    if mouseRect.colliderect(yellowButtonRect) and pygame.mouse.get_pressed()[0]:
        color = YELLOW
    if mouseRect.colliderect(blueButtonRect) and pygame.mouse.get_pressed()[0]:
        color = BLUE
    if mouseRect.colliderect(blackButtonRect) and pygame.mouse.get_pressed()[0]:
        color = BLACK
    if mouseRect.colliderect(greenButtonRect) and pygame.mouse.get_pressed()[0]:
        color = GREEN
    if mouseRect.colliderect(purpleButtonRect) and pygame.mouse.get_pressed()[0]:
        color = PURPLE
    if mouseRect.colliderect(pinkButtonRect) and pygame.mouse.get_pressed()[0]:
        color = PINK
    if mouseRect.colliderect(brownButtonRect) and pygame.mouse.get_pressed()[0]:
        color = BROWN
    if mouseRect.colliderect(grayButtonRect) and pygame.mouse.get_pressed()[0]:
        color = GRAY
    if mouseRect.colliderect(eraserButtonRect) and pygame.mouse.get_pressed()[0]:
        eraserMode = True
        color = WHITE
    if mouseRect.colliderect(resetButtonRect) and pygame.mouse.get_pressed()[0]:
        layer1 = []
        layer2 = []
        layer3 = []
        layer4 = []
        layer5 = []
        layers = [layer1,layer2,layer3,layer4,layer5]
        screen.fill((255,255,255))
    if mouseRect.colliderect(lineButtonRect) and pygame.mouse.get_pressed()[0]:
        lineMode = True
        line = 1
    if mouseRect.colliderect(circleButtonRect) and pygame.mouse.get_pressed()[0]:
        circleMode = True
        circle = 1
    if mouseRect.colliderect(fullCircleButtonRect) and pygame.mouse.get_pressed()[0]:
        circleMode = True
        fullCircleMode = True
        circle = 1
    if mouseRect.colliderect(rectangleButtonRect) and pygame.mouse.get_pressed()[0]:
        rectMode = True
        rectangle = 1
    if mouseRect.colliderect(fullRectangleButtonRect) and pygame.mouse.get_pressed()[0]:
        rectMode = True
        fullRectMode = True
        rectangle = 1
    if mouseRect.colliderect(sizeUpButtonRect) and pygame.mouse.get_pressed()[0]:
        brushSize += 1
        time.sleep(0.06)
    if mouseRect.colliderect(sizeDownButtonRect) and pygame.mouse.get_pressed()[0]:
        brushSize -= 1
        time.sleep(0.06)
    if mouseRect.colliderect(fillButtonRect) and pygame.mouse.get_pressed()[0]:
        layer1 = []
        layer2 = []
        layer3 = []
        layer4 = []
        layer5 = []
        layers = [layer1,layer2,layer3,layer4,layer5]
        screen.fill(color)
                
    surf = pygame.transform.scale(screen,WINDOW_SIZE)
    screen.blit(surf, (0, 0))
    pygame.display.update()
    clock.tick(10000000)



