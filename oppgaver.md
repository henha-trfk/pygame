# Oppgaver 
## Oppgave 1
Åpne forste_eksempel.py og kjør det (ved å kopiere koden over på din pc for eksempel).

1. Kjør programmet for å sjekke hva som skjer.
2. Les gjennom koden. Hvordan sjekker pygame at du trykker på taster? Hva skjer når du avslutter vinduet?

## Oppgave 2
Endre på programmet, du kan for eksempel.

- Endre farten til rektangelet.
- Endre størrelsen og fargen på rektangelet.
- Endre startposisjonen.
- Hindre rektangelet i å forlate vinduet.
- Legge til muligheten for å avslutte spillet med Escape-tasten.

## Oppgave 3
Vi fortsetter til plattform1.py. I dette spillet kan man hoppe, og det er kollisjon mellom rektangler.

1. Kjør spillet. Hvordan kan du endre på spillet slik at det er mulig å hoppe oppå?
2. Endre på tyngdekraft, hoppekraft og flytt rektangelet ned, alle måter å få til å hoppe oppå.
3. Endre på plattformen, gjør den smalere og flytt den sidelengs. Juster slik at du akkurat greier å hoppe oppå.
4. Forklar (på ark, med figurer) hvordan dette programmet simulerer akselerasjon i tyngdefeltet.
5. Legg inn en ny plattform som du kan hoppe videre til.
``` plattform2 = pygame.Rect(550, 250, 150, 20)```

## Oppgave 4
Vi går videre til plattform2.py. Nå er det flere plattformer, og de er alle lagt i en liste. 

1. Les gjennom programmet og forklar hvordan denne lista med plattformer påvirker koden.
2. Juster på plattformene slik at det blir 5-10 hopp med passende vanskelighetsgrad.

## Oppgave 5 
Ta utgangspunkt i plattform3.py.
1. Kjør programmet. Hva er annerledes med dette? Les gjennom koden.
2. Legg inn at spillet avsluttes hvis man havner for langt ned (utenfor skjemen).
3. Åpen oppgave: Gjør til at det er variasjon i hoppene oppover. Du kan bruke random-biblioteket, og du kan prøve å bruke info om rektanglet du er på til å lage neste rektangel.

