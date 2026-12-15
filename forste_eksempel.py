# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 09:18:55 2026

@author: henha
"""

import pygame

pygame.init()

vindu = pygame.display.set_mode((800, 600))
klokke = pygame.time.Clock()

x = 100
y = 100
fart = 5

kjører = True

while kjører:
    for hendelse in pygame.event.get():
        if hendelse.type == pygame.QUIT:
            kjører = False

    taster = pygame.key.get_pressed()

    if taster[pygame.K_LEFT]:
        x -= fart
    if taster[pygame.K_RIGHT]:
        x += fart
    if taster[pygame.K_UP]:
        y -= fart
    if taster[pygame.K_DOWN]:
        y += fart

    vindu.fill("white")
    pygame.draw.rect(vindu, "red", (x, y, 50, 50))
    pygame.display.flip()

    klokke.tick(60)

pygame.quit()