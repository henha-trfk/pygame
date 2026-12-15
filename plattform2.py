import pygame

pygame.init()

vindu = pygame.display.set_mode((800, 600))
klokke = pygame.time.Clock()

# Spilleren
spiller = pygame.Rect(100, 500, 50, 50)

# Plattformene
plattformer = [
    pygame.Rect(150, 450, 150, 20),
    pygame.Rect(350, 350, 150, 20),
    pygame.Rect(550, 250, 150, 20),
    pygame.Rect(300, 150, 150, 20)
]

# Bevegelse
fart = 5
fart_y = 0
tyngdekraft = 0.5
hoppekraft = -12
på_bakken = False

kjører = True

while kjører:
    for hendelse in pygame.event.get():
        if hendelse.type == pygame.QUIT:
            kjører = False

    # Tastaturstyring
    taster = pygame.key.get_pressed()

    if taster[pygame.K_LEFT]:
        spiller.x -= fart

    if taster[pygame.K_RIGHT]:
        spiller.x += fart

    if taster[pygame.K_SPACE] and på_bakken:
        fart_y = hoppekraft
        på_bakken = False

    # Tyngdekraft
    gammel_bunn = spiller.bottom
    fart_y += tyngdekraft
    spiller.y += round(fart_y)

    på_bakken = False

    # Kollisjon med plattformene
    for plattform in plattformer:
        if spiller.colliderect(plattform):
            if fart_y >= 0 and gammel_bunn <= plattform.top:
                spiller.bottom = plattform.top
                fart_y = 0
                på_bakken = True

    # Kollisjon med bakken
    if spiller.bottom >= 600:
        spiller.bottom = 600
        fart_y = 0
        på_bakken = True

    # Tegning
    vindu.fill("white")

    pygame.draw.rect(vindu, "red", spiller)

    for plattform in plattformer:
        pygame.draw.rect(vindu, "blue", plattform)

    pygame.display.flip()
    klokke.tick(60)

pygame.quit()
