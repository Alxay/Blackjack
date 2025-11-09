from deck import create_deck, deal, calculate_hand_value
from display import display
from game import player_choice, dealer_choice

def main():
    deck = create_deck()
    player = deal(deck, [], 2)
    dealer = deal(deck, [], 2)

    while True:
        pp = calculate_hand_value(player)
        dp = calculate_hand_value(dealer)
        display(player, dealer, pp, dp, False)
        if pp > 21:
            break

        move = player_choice(deck, player, pp)
        if move == 2:
            break

    dp = dealer_choice(deck, dealer, dp, pp)
    display(player, dealer, pp, dp, True)

    if pp > 21:
        print("You bust! Dealer wins!")
    elif dp > 21:
        print("Dealer busts! You win!")
    elif dp > pp:
        print("Dealer wins!")
    elif dp < pp:
        print("You win!")
    else:
        print("Push!")

if __name__ == "__main__":
    main()
