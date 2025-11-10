from game import Game

# Test 1: Split nie powinien działać dla Q+J (różne karty)
print("=== Test 1: Q+J - Should NOT allow split ===")
g = Game()
g.player_hand.cards = ['hQ', 'dJ']
result = g.actions.split()
print(f"Result: {result} (should be None)")

# Test 2: Split powinien działać dla 8+8 (identyczne)
print("\n=== Test 2: 8+8 - Should allow split ===")
g2 = Game()
g2.player_hand.cards = ['h8', 'd8']
result = g2.actions.split()
print(f"Result: {result} (should be 3)")
if result == 3:
    print(f"Hand 1: {g2.player_hand.cards}")
    print(f"Hand 2: {g2.player_hand2.cards}")

# Test 3: Dealer dobiera do minimum 17
print("\n=== Test 3: Dealer plays to 17 minimum ===")
g3 = Game()
g3.dealer_hand.cards = ['h6', 'd9']  # 15
g3.player_hand.cards = ['h10', 'd6']  # 16
print(f"Dealer starts with: {g3.dealer_hand.cards} = {g3.dealer_hand.calculate_hand_value()}")
print(f"Player has: {g3.player_hand.cards} = {g3.player_hand.calculate_hand_value()}")
result = g3.dealer.play()
print(f"Dealer final: {g3.dealer_hand.cards} = {result}")
print(f"Should be >= 17: {result >= 17}")
