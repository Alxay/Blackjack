
from deck import deal, calculate_hand_value

def player_choice(deck, player, pp, p2=False):
    if pp < 21:
        try:
            if p2:
                move = int(input("What do you want to do for your second hand? (1 - hit, 2 - stand, 3 - split): ")) #TODO dodaj walutę, double down, insurance
            else:
                move = int(input("What do you want to do? (1 - hit, 2 - stand, 3 - split): ")) #TODO dodaj walutę, double down, insurance
        except ValueError:
            print("That choice doesn't exist.")
            return None

        if move not in (1, 2, 3):
            print("That choice doesn't exist.")
            return None
        elif move == 1:
            print("You chose to hit.")
            deal(deck, player, 1)
            return 1
        elif move == 2:
            print("You stand.")
            return 2
        elif move == 3:
            if len(player) == 2:
                r0 = player[0][:-1]
                r1 = player[1][:-1]
                print(r0, r1)
                ten_values = {'10', 'J', 'Q', 'K'}
                if r0 == r1:
                    print("You chose to split.")
                    return 3
                elif r0 in ten_values and r1 in ten_values:
                    print("You chose to split.")
                    return 3
                else:
                    print("You cannot split this hand.")
                    return None
            else:
                print("You cannot split this hand.")
                return None
    return 2

def dealer_choice(deck, dealer, dp, pp):
    while dp < pp:
        deal(deck, dealer, 1)
        dp = calculate_hand_value(dealer)
    return dp
