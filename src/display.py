from deck import calculate_hand_value

def display(player, dealer, pp, dp, dealer_visible):
    print("===================================")
    print("Player: " + ", ".join(player) + f" | Points: {pp}")
    if dealer_visible:
        print("Dealer: " + ", ".join(dealer) + f" | Points: {dp}")
    else:
        print("Dealer: " + dealer[0] + f", __ | Points: {calculate_hand_value([dealer[0]])} + ?")
    print("===================================")
