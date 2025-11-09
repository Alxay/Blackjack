from deck import deal, calculate_hand_value

def player_choice(deck, player, pp):
    if pp < 21:
        try:
            move = int(input("What do you want to do? (1 - hit, 2 - stand): "))
        except ValueError:
            print("That choice doesn't exist.")
            return None

        if move not in (1, 2):
            print("That choice doesn't exist.")
            return None
        elif move == 1:
            print("You chose to hit.")
            deal(deck, player, 1)
            return 1
        elif move == 2:
            print("You stand.")
            return 2
    return 2

def dealer_choice(deck, dealer, dp, pp):
    while dp < pp:
        deal(deck, dealer, 1)
        dp = calculate_hand_value(dealer)
    return dp
