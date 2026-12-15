
import pygame
import random

pygame.init()

# Speles logs
screen = pygame.display.set_mode((700, 500))
pygame.display.set_caption("Monetu vacejs")

# Krasas
FONS = (20, 25, 50)
BALTS = (255, 255, 255)
DZELTENS = (255, 210, 30)
ZILS = (40, 140, 255)
ADA = (255, 190, 140)
ZAĻS = (40, 200, 100)
SARKANS = (220, 40, 50)
MELNS = (20, 20, 20)
BALTS_1 = (20, 20, 20)


# Fonti
fonts = pygame.font.SysFont("arial", 30, bold=True)
liels_fonts = pygame.font.SysFont("arial", 55, bold=True)

# Speletajs un objekti
player = pygame.Rect(50, 50, 40, 60)
coin = pygame.Rect(300, 200, 25, 25)
danger = pygame.Rect(450, 250, 45, 60)

# Skana
pygame.mixer.init()
skana = pygame.mixer.Sound("coin.aiff")

# Mainigie
punkti = 0
ATRUMS = 5
clock = pygame.time.Clock()
uzvareji = False
zaudeji = False

# Cilvecina zimešana
def zime_speletaju(x, y):
    pygame.draw.circle(screen, ADA, (x + 20, y + 10), 12)
    pygame.draw.rect(screen, ZILS, (x + 7, y + 23, 26, 25))
    pygame.draw.line(screen, MELNS, (x + 13, y + 45), (x + 10, y + 60), 5)
    pygame.draw.line(screen, MELNS, (x + 27, y + 45), (x + 30, y + 60), 5)
    pygame.draw.line(screen, ADA, (x + 7, y + 28), (x, y + 40), 5)
    pygame.draw.line(screen, ADA, (x + 33, y + 28), (x + 40, y + 40), 5)
    pygame.draw.circle(screen, MELNS, (x + 16, y + 9), 2)
    pygame.draw.circle(screen, MELNS, (x + 24, y + 9), 2)

# Zombija zimesana
def zime_zombiju(x, y):
    pygame.draw.circle(screen, ZAĻS, (x + 22, y + 12), 13)
    pygame.draw.rect(screen, ZAĻS, (x + 8, y + 25, 29, 25))
    pygame.draw.line(screen, MELNS, (x + 15, y + 48), (x + 12, y + 60), 5)
    pygame.draw.line(screen, MELNS, (x + 30, y + 48), (x + 34, y + 60), 5)
    pygame.draw.line(screen, ZAĻS, (x + 8, y + 30), (x, y + 42), 5)
    pygame.draw.line(screen, ZAĻS, (x + 37, y + 30), (x + 45, y + 42), 5)
    pygame.draw.circle(screen, SARKANS, (x + 17, y + 10), 3)
    pygame.draw.circle(screen, SARKANS, (x + 27, y + 10), 3)
    pygame.draw.line(screen, MELNS, (x + 16, y + 19), (x + 28, y + 19), 2)

running = True

while running:

    screen.fill(FONS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if not uzvareji and not zaudeji:

        if keys[pygame.K_LEFT]:
            player.x -= ATRUMS
        if keys[pygame.K_RIGHT]:
            player.x += ATRUMS
        if keys[pygame.K_UP]:
            player.y -= ATRUMS
        if keys[pygame.K_DOWN]:
            player.y += ATRUMS

    player.clamp_ip(screen.get_rect())

    # Monetas savaksana
    if player.colliderect(coin) and not uzvareji and not zaudeji:
        punkti += 1
        skana.play()
        coin.x = random.randint(0, 675)
        coin.y = random.randint(50, 475)

    # Pieskaroties zombijam, zaude
    if player.colliderect(danger) and not uzvareji:
        zaudeji = True

    # Uzvara
    if punkti >= 10:
        uzvareji = True

    # Moneta
    pygame.draw.circle(screen, DZELTENS, coin.center, 13)
    pygame.draw.circle(screen, BALTS, coin.center, 13, 2)

    # Cilvecini
    zime_speletaju(player.x, player.y)
    zime_zombiju(danger.x, danger.y)

    # Punkti
    teksts = fonts.render("Punkti: " + str(punkti), True, BALTS)
    screen.blit(teksts, (20, 15))

    # Norade
    norade = pygame.font.SysFont("arial", 18).render(
        "BULTINAS = KUSTIBA | MERKIS = 10 PUNKTI",
        True, BALTS
    )
    screen.blit(norade, (250, 23))

    # Uzvara
    if uzvareji:
        uzvara = liels_fonts.render("TU UZVAREJI!", True, DZELTENS)
        screen.blit(uzvara, (190, 210))

    # Zaudejums
    if zaudeji:
        zaudejums = liels_fonts.render("TU ZAUDĒJI!", True, SARKANS)
        screen.blit(zaudejums, (190, 210))

    pygame.display.update()

    if uzvareji or zaudeji:
        pygame.time.wait(2000)
        running = False

    clock.tick(60)

pygame.quit()
