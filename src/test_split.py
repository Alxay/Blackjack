from game import Game
from deck import Deck

g = Game()
# Ustawiam ręce do testowania split (dwie ósemki)
g.player_hand.cards = ['h8', 's8']
g.dealer_hand.cards = ['c10', 'd5']

print("=== Test Split ===")
print("Player's Hand:", g.player_hand.cards)
print("Dealer's Hand:", g.dealer_hand.cards[0], "+ ?")

result = g.split()
if result == 3:
    print("\nAfter split:")
    print("Hand 1:", g.player_hand.cards, "=", g.player_hand.calculate_hand_value())
    print("Hand 2:", g.player_hand2.cards, "=", g.player_hand2.calculate_hand_value())
