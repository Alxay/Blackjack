
class Hand:
    def __init__(self, deck, start_cards=2):
        self.cards = deck.deal([], start_cards)

    def calculate_hand_value(self, dealer=False):
        value = 0
        aces = 0
        if dealer:
            cards_to_evaluate = self.cards[1:]
        else:
            cards_to_evaluate = self.cards
        
        for card in cards_to_evaluate:
            rank = card[1:]
            if rank in ['J', 'Q', 'K']:
                value += 10
            elif rank == 'A':
                aces += 1
                value += 11
            else:
                value += int(rank)
        
        while value > 21 and aces:
            value -= 10
            aces -= 1
        return value
    
    def add_card(self, card):
        self.cards.append(card)

    def split(self, deck):
        card = self.cards.pop()
        new_hand = Hand.__new__(Hand)
        new_hand.cards = [card]
        # Dobierz nową kartę do obu rąk
        deck.deal(self.cards, 1)
        deck.deal(new_hand.cards, 1)
        return new_hand
