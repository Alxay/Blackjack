from game import Game

# Test 1: Split - Q+J nie powinno działać
print("=== Test 1: Q+J Split (should fail) ===")
g1 = Game()
g1.player_hand.cards = ['hQ', 'dJ']
result = g1.actions.split()
print(f"Result: {result} (expected: None)\n")

# Test 2: Split - 8+8 powinno działać
print("=== Test 2: 8+8 Split (should work) ===")
g2 = Game()
g2.player_hand.cards = ['h8', 'd8']
result = g2.actions.split()
print(f"Result: {result} (expected: 3)")
if result == 3:
    print(f"Hand 1: {g2.player_hand.cards}")
    print(f"Hand 2: {g2.player_hand2.cards}\n")

# Test 3: Double down z bustem
print("=== Test 3: Double down with bust ===")
g3 = Game(100)
g3.betting.bet = 20
g3.betting.money = 80
g3.player_hand.cards = ['h10', 'd9']  # 19
g3.dealer_hand.cards = ['s5', 'h2']   # 7
print(f"Before: Player {g3.player_hand.cards} = {g3.player_hand.calculate_hand_value()}")
print(f"Dealer: {g3.dealer_hand.cards} = {g3.dealer_hand.calculate_hand_value()}")
print(f"Bet: ${g3.betting.bet}, Money: ${g3.betting.money}")

# Symulacja double down - dodajmy kartę która spowoduje bust
g3.deck.cards = ['c5']  # Następna karta = 5, razem 24 (bust)
result = g3.actions.double_down()
print(f"\nAfter double down:")
print(f"Player: {g3.player_hand.cards} = {g3.player_hand.calculate_hand_value()}")
print(f"Bet: ${g3.betting.bet}")
print(f"Result: {result} (should be 2 for stand)")
print(f"Is bust: {g3.player_hand.calculate_hand_value() > 21}")
