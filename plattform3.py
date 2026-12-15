import pygame

pygame.init()

BREDDE = 800
HOYDE = 600

vindu = pygame.display.set_mode((BREDDE, HOYDE))
klokke = pygame.time.Clock()

# Spilleren
spiller = pygame.Rect(100, 500, 40, 40)

# Plattformene
plattformer = []

for i in range(30):
    x = 100 + i * 100
    y = 550 - i * 100
    plattformer.append(pygame.Rect(x, y, 150, 20))

# Bevegelse
fart = 5
fart_y = 0
tyngdekraft = 0.5
hoppekraft = -12
pa_bakken = False

# Kamera
kamera_x = 0
kamera_y = 0

kjorer = True

while kjorer:

    # Hendelser
    for hendelse in pygame.event.get():
        if hendelse.type == pygame.QUIT:
            kjorer = False

        if hendelse.type == pygame.KEYDOWN:
            if hendelse.key == pygame.K_ESCAPE:
                kjorer = False

    # Tastatur
    taster = pygame.key.get_pressed()

    if taster[pygame.K_LEFT]:
        spiller.x -= fart

    if taster[pygame.K_RIGHT]:
        spiller.x += fart

    if taster[pygame.K_SPACE] and pa_bakken:
        fart_y = hoppekraft
        pa_bakken = False

    # Tyngdekraft
    gammel_bunn = spiller.bottom

    fart_y += tyngdekraft
    spiller.y += round(fart_y)

    pa_bakken = False

    # Kollisjon med plattformene
    for plattform in plattformer:
        if spiller.colliderect(plattform):
            if fart_y >= 0 and gammel_bunn <= plattform.top:
                spiller.bottom = plattform.top
                fart_y = 0
                pa_bakken = True

    # Kameraet følger spilleren sidelengs
    kamera_x = spiller.centerx - BREDDE // 2

    # Kameraet følger spilleren oppover
    if spiller.y - kamera_y < 250:
        kamera_y = spiller.y - 250

    # Tegning
    vindu.fill("white")

    for plattform in plattformer:
        skjerm_plattform = plattform.move(-kamera_x, -kamera_y)
        pygame.draw.rect(vindu, "blue", skjerm_plattform)

    skjerm_spiller = spiller.move(-kamera_x, -kamera_y)
    pygame.draw.rect(vindu, "red", skjerm_spiller)

    pygame.display.flip()
    klokke.tick(60)

pygame.quit()
