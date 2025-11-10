from game import Game

# Test 1: Krupier ma asa - insurance dostępny
print("=== Test 1: Dealer shows Ace - Insurance available ===")
g = Game()
g.money = 100
g.bet = 20
g.player_hand.cards = ['h10', 'dK']  # Gracz ma 20
g.dealer_hand.cards = ['sA', 'h9']   # Krupier ma asa i 9 (nie blackjack)

print(f"Player: {g.player_hand.cards} = {g.player_hand.calculate_hand_value()}")
print(f"Dealer shows: {g.dealer_hand.cards[0]}")
print(f"Money: ${g.money}, Bet: ${g.bet}")
print(f"Dealer has Ace: {g.dealer_Ace()}")

# Symuluj insurance
print("\nTaking insurance...")
g.insurance()
print(f"Final money: ${g.money}")

# Test 2: Krupier ma asa i blackjack
print("\n\n=== Test 2: Dealer has Blackjack - Insurance wins ===")
g2 = Game()
g2.money = 100
g2.bet = 20
g2.player_hand.cards = ['h10', 'dK']   # Gracz ma 20
g2.dealer_hand.cards = ['sA', 'hK']    # Krupier ma blackjack (A + K)

print(f"Player: {g2.player_hand.cards} = {g2.player_hand.calculate_hand_value()}")
print(f"Dealer shows: {g2.dealer_hand.cards[0]}")
print(f"Dealer full hand: {g2.dealer_hand.cards}")
print(f"Dealer value: {g2.dealer_hand.calculate_hand_value()}")
print(f"Money: ${g2.money}, Bet: ${g2.bet}")

print("\nTaking insurance...")
g2.insurance()
print(f"Final money: ${g2.money}")

# Test 3: Krupier nie ma asa
print("\n\n=== Test 3: Dealer shows 10 - No Insurance option ===")
g3 = Game()
g3.money = 100
g3.bet = 20
g3.player_hand.cards = ['h10', 'dK']
g3.dealer_hand.cards = ['s10', 'h9']

print(f"Player: {g3.player_hand.cards} = {g3.player_hand.calculate_hand_value()}")
print(f"Dealer shows: {g3.dealer_hand.cards[0]}")
print(f"Dealer has Ace: {g3.dealer_Ace()}")
print("Insurance should NOT be available")
