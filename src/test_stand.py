from game import Game

g = Game()
print('=== START ===')
print('Player:', g.player_hand.cards, '=', g.player_hand.calculate_hand_value())
print('Dealer visible:', g.dealer_hand.cards[0])

print('\n=== STAND ===')
g.stand()
d_result = g.dealer_choice()
print('Dealer dobiera do wartosci gracza...')
print('Dealer final:', g.dealer_hand.cards, '=', d_result)
print('Player final:', g.player_hand.cards, '=', g.player_hand.calculate_hand_value())

print('\n=== WYNIK ===')
p_val = g.player_hand.calculate_hand_value()
if d_result > 21:
    print('Dealer BUST! Player wins!')
elif d_result > p_val:
    print('Dealer wins!')
elif d_result < p_val:
    print('Player wins!')
else:
    print('Draw!')
