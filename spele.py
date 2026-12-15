# Pievieno pygame bibliotēku spēles veidošanai
import pygame
# Pievieno random bibliotēku nejaušu skaitļu izvēlei
import random
# Inicializē jeb ieslēdz pygame
pygame.init()

# Speles logs
# Izveido spēles logu ar platumu 700 un augstumu 500 pikseļi
screen = pygame.display.set_mode((700, 500))

# Uzstāda spēles loga nosaukumu
pygame.display.set_caption("Monetu vacejs")

# Krasas
# Krāsas tiek veidotas ar RGB vērtībām
FONS = (20, 25, 50)
BALTS = (255, 255, 255)
DZELTENS = (255, 210, 30)
ZILS = (40, 140, 255)
ADA = (255, 190, 140)
ZAĻS = (40, 200, 100)
SARKANS = (220, 40, 50)
MELNS = (20, 20, 20)



# Fonti
# Izveido fontu punktu attēlošanai
fonts = pygame.font.SysFont("arial", 30, bold=True)

# Izveido lielāku fontu uzvaras un zaudējuma tekstam
liels_fonts = pygame.font.SysFont("arial", 55, bold=True)

# Attelu ielade
bilde_speletajs = pygame.image.load("sprite.png").convert_alpha()
bilde_zombijs = pygame.image.load("1.png").convert_alpha()

#Maina attēlu izmērus
bilde_speletajs = pygame.transform.scale(bilde_speletajs, (40, 40))
bilde_zombijs = pygame.transform.scale(bilde_zombijs, (80, 80))



# Speletajs un objekti
# Izveido spēlētāja taisnstūri un nosaka tā sākuma atrašanās vietu un izmēru
player = pygame.Rect(50, 50, 40, 60)
coin = pygame.Rect(300, 200, 25, 25)
danger = pygame.Rect(450, 250, 45, 60)

# Skana
pygame.mixer.init()
skana = pygame.mixer.Sound("coin.wav")

# Mainigie
punkti = 0
ATRUMS = 5
clock = pygame.time.Clock()
uzvareji = False
zaudeji = False


# GALVENAIS SPELES CIKLS
# Spēle darbojas, kamēr running ir True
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
    
    # Speletaja un zombija atteli
    screen.blit(bilde_speletajs, player)
    screen.blit(bilde_zombijs, danger)
   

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
