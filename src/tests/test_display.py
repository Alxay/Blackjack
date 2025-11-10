from game import Game

g = Game()
print('=== Przed końcem gry (ukryta karta) ===')
g.display_hands(show_dealer=False)

print('\n=== Po końcu gry (pokazane wszystkie karty) ===')
g.display_hands(show_dealer=True)
