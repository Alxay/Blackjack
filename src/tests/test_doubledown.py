from game import Game

print("=== Test: Double down bez wystarczających pieniędzy ===")
g = Game(100)
g.betting.place_bet = lambda: None  # Pomijamy input
g.betting.bet = 100
g.betting.money = 0

g.player_hand.cards = ['h10', 'd5']
g.dealer_hand.cards = ['s5', 'h2']

print(f"Player: {g.player_hand.cards} = {g.player_hand.calculate_hand_value()}")
print(f"Dealer: {g.dealer_hand.cards[0]} + ?")
print(f"Money: ${g.betting.money}, Bet: ${g.betting.bet}")
print("\nTrying double down...")

result = g.actions.double_down()
print(f"Result: {result} (expected: None)")
print(f"Money after failed double down: ${g.betting.money} (should still be $0)")
print(f"Bet after failed double down: ${g.betting.bet} (should still be $100)")
