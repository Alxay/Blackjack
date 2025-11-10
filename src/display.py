class Display:

    def show_hands(self, player_hand, dealer_hand, player_points, dealer_points, hide_dealer_card=True):
        print("\n=== Current Hands ===")
        print("Player's Hand:", player_hand.cards, "Value:", player_points)
        if hide_dealer_card:
            print("Dealer's Hand: [", dealer_hand.cards[0], f", ] {dealer_points} + ?")
        else:
            print("Dealer's Hand:", dealer_hand.cards, "Value:", dealer_points)
    
    def show_split_hands(self, player_hand1, player_hand2, dealer_hand, player1_points, player2_points, dealer_points, hide_dealer_card=True):
        print("\n=== Current Hands ===")
        print("Player's First Hand:", player_hand1.cards, "Value:", player1_points)
        print("Player's Second Hand:", player_hand2.cards, "Value:", player2_points)
        if hide_dealer_card:
            print("Dealer's Hand: [", dealer_hand.cards[0], f", ] {dealer_points} + ?]")
        else:
            print("Dealer's Hand:", dealer_hand.cards, "Value:", dealer_points)