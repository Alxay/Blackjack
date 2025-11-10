class PlayerActions:
    """Akcje dostępne dla gracza"""
    
    def __init__(self, game):
        self.game = game
    
    def hit(self, hand=None):
        """Dobierz kartę"""
        print("You chose to hit.")
        if hand is None:
            hand = self.game.player_hand
        else:
            hand = self.game.player_hand2
        self.game.deck.deal(hand.cards, 1)
        return 1
    
    def stand(self):
        """Zatrzymaj się"""
        print("You stand.")
        return 2
    
    def split(self):
        """Rozdziel parę kart (tylko identyczne rangi)"""
        if len(self.game.player_hand.cards) == 2:
            r0 = self.game.player_hand.cards[0][1:]
            r1 = self.game.player_hand.cards[1][1:]
            
            # Tylko identyczne rangi (8+8, Q+Q, K+K, ale NIE Q+J)
            if r0 == r1:
                print("You chose to split.")
                new_hand = self.game.player_hand.split(self.game.deck)
                self.game.player_hand2 = new_hand
                return 3
        
        print("You cannot split this hand.")
        return None
    
    def double_down(self):
        """Podwój stawkę i dobierz jedną kartę"""
        if self.game.betting.bet > self.game.betting.money:
            print(f"Not enough money to double down! You need ${self.game.betting.bet} more.")
            return None
        self.game.betting.money -= self.game.betting.bet
        self.game.betting.bet *= 2
        print(f"Bet doubled to: ${self.game.betting.bet}")
        print(f"Remaining money: ${self.game.betting.money}")
        self.hit()
        # Zwróć 2 (stand) aby zakończyć turę gracza
        return 2
    
    def insurance(self):
        """Ubezpieczenie przeciwko blackjackowi krupiera"""
        insurance_bet = self.game.betting.bet / 2
        if insurance_bet > self.game.betting.money:
            print(f"Not enough money for insurance! You need ${insurance_bet} more.")
            return
        self.game.betting.money -= insurance_bet
        print(f"Insurance bet placed: ${insurance_bet}")
        print(f"Remaining money: ${self.game.betting.money}")
        
        # Sprawdź pełną wartość ręki krupiera
        if self.game.dealer_hand.calculate_hand_value() == 21:
            print("Dealer has blackjack! Insurance pays 2:1.")
            winnings = insurance_bet * 3  # Zwrot stawki + 2x wygrana
            self.game.betting.money += winnings
            print(f"You won ${insurance_bet * 2}! Total: ${self.game.betting.money}")
        else:
            print("Dealer does not have blackjack. You lose the insurance bet.")
    
    def get_player_choice(self):
        """Pobierz wybór gracza"""
        if self.game.player_hand.calculate_hand_value() >= 21:
            return 2
        
        try:
            if not self.game.dealer.has_ace():
                move = int(input("What do you want to do? (1 - hit, 2 - stand, 3 - split, 4 - double down): "))
                options = 4
            else:
                move = int(input("What do you want to do? (1 - hit, 2 - stand, 3 - split, 4 - double down, 5 - Insurance): "))
                options = 5
        except ValueError:
            print("That choice doesn't exist.")
            return None

        if move not in range(1, options + 1):
            print("That choice doesn't exist.")
            return None
        elif move == 1:
            self.hit()
            return 1    
        elif move == 2:
            self.stand()
            return 2
        elif move == 3:
            return 3
        elif move == 4:
            result = self.double_down()
            # Jeśli double down się nie udał, pozwól wybrać ponownie
            if result is None:
                return None
            return 4
        elif move == 5:
            self.insurance()
            return 5
        return 2
