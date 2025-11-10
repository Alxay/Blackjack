class SplitMode:
    """Tryb gry po podzieleniu kart"""
    
    def __init__(self, game):
        self.game = game
    
    def play(self):
        """Gra dla obu rąk po splicie"""
        # Gra dla pierwszej ręki
        print("\n=== Playing first hand ===")
        self._play_hand(self.game.player_hand, "First hand")
        
        # Gra dla drugiej ręki
        print("\n=== Playing second hand ===")
        self._play_hand(self.game.player_hand2, "Second hand")
        
        # Krupier gra
        dealer_points = self.game.dealer.play()
        player1_points = self.game.player_hand.calculate_hand_value()
        player2_points = self.game.player_hand2.calculate_hand_value()
        
        print("\n=== Results ===")
        self.game.display_split(show_dealer=True)
        
        # Wyniki dla obu rąk
        wins = 0
        for idx, p_points in enumerate([player1_points, player2_points], start=1):
            if p_points > 21:
                print(f"Hand {idx} busts! Dealer wins!")
            elif dealer_points > 21:
                print(f"Dealer busts! Hand {idx} wins!")
                wins += 1
            elif dealer_points > p_points:
                print(f"Dealer wins against hand {idx}!")
            elif p_points > dealer_points:
                print(f"Hand {idx} wins!")
                wins += 1
            else:
                print(f"Hand {idx} draws with dealer!")
                self.game.betting.money += self.game.betting.bet
        
        # Wypłata wygranych
        if wins > 0:
            winnings = wins * self.game.betting.bet * 2
            self.game.betting.money += winnings
            print(f"\nYou won ${wins * self.game.betting.bet} from {wins} hand(s)! Total: ${self.game.betting.money}")
        else:
            print(f"\nYou lost ${self.game.betting.bet * 2}. Total: ${self.game.betting.money}")
    
    def _play_hand(self, hand, hand_name):
        """Gra dla pojedynczej ręki"""
        while True:
            self.game.display_split()
            if hand.calculate_hand_value() >= 21:
                break
            
            try:
                move = int(input(f"{hand_name} - What do you want to do? (1 - hit, 2 - stand): "))
            except ValueError:
                print("That choice doesn't exist.")
                continue
            
            if move not in (1, 2):
                print("That choice doesn't exist.")
                continue
            elif move == 1:
                print("You chose to hit.")
                self.game.deck.deal(hand.cards, 1)
                if hand.calculate_hand_value() > 21:
                    break
            elif move == 2:
                print("You stand.")
                break
