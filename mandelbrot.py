import pygame, cmath

width, height = 400, 400
scaleX, scaleY = 100, 100
offsetX, offsetY = 1, 0
i = cmath.sqrt(-1)

pygame.init()
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Mandelbrot Set")

def toScreen(cartX, cartY):
    screenX = cartX + width/2
    screenY = height/2 - cartY
    return screenX, screenY

def cartX(screenX):
    return (screenX - width/2) / scaleX - offsetX

def toCartY(screenY):
    return (height/2 - screenY) / scaleY - offsetY

def f(z, c):
    return z**2 + c

rendered = False
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            screen.fill((0, 0, 0))
            mousePos = pygame.mouse.get_pos()
            offsetX = mousePos[0] / width / 2
            offsetY = mousePos[1] / height / 2
            scaleX += 150
            scaleY += 150
            rendered = False

    if not rendered:
        r = list(range(0,width,4)) + list(range(2, width, 4)) + list(range(1, width, 2))
        for x in r:
            x0 = cartX(x)
            if x0 < -2:
                pygame.draw.line(screen, (100, 0, 255), (x, 0), (x, height))
            for y in range(0, height):
                y0 = toCartY(y)
                maxIterations = 1000
                iteration = 0
                z = 0
                if -0.6 < x0 < 0.2 and -0.4 < y0 < 0.4:
                    continue
                if -1.15 < x0 < -0.85 and -0.2 < y0 < 0.2:
                    continue
                while iteration <= maxIterations:
                    z = f(z, x0 + y0 * i)
                    if z.real**2 + z.imag**2 >= 4:
                        red = iteration * 8
                        if red > 255: red = 255
                        green = 100 - red
                        if green < 0: green = 0
                        colour = (red, green, 255)
                        screen.set_at((x, y), colour)
                        break
                    iteration += 1
            pygame.display.update()
        rendered = True
                

pygame.quit()
exit()