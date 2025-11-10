from game import Game

g = Game()
g.player_hand.cards = ['d10', 'h10']
g.dealer_hand.cards = ['c6', 'd5']

print("Player's Hand:", g.player_hand.cards)
print("Can split?", len(g.player_hand.cards) == 2)

r0 = g.player_hand.cards[0][1:]
r1 = g.player_hand.cards[1][1:]
print(f"r0 = '{r0}', r1 = '{r1}'")
print(f"r0 == r1: {r0 == r1}")

result = g.split()
print(f"Split result: {result}")

if result == 3:
    print("\nAfter split:")
    print("Hand 1:", g.player_hand.cards, "=", g.player_hand.calculate_hand_value())
    print("Hand 2:", g.player_hand2.cards, "=", g.player_hand2.calculate_hand_value())
