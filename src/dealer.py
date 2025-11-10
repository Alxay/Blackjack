class Dealer:
    
    def __init__(self, dealer_hand, deck, player_hand):
        self.dealer_hand = dealer_hand
        self.deck = deck
        self.player_hand = player_hand
    
    def has_ace(self):
        if self.dealer_hand.cards[0][1:] == 'A':
            return True
        return False
    
    def play(self):
        while self.dealer_hand.calculate_hand_value() < self.player_hand.calculate_hand_value():
            self.deck.deal(self.dealer_hand.cards, 1)
        return self.dealer_hand.calculate_hand_value()
