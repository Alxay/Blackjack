from hand import Hand
from deck import Deck
from display import Display
from betting import BettingManager
from player_actions import PlayerActions
from dealer import Dealer
from game_modes import SplitMode


class Game:
    def __init__(self, money=100):
        self.deck = Deck()
        self.player_hand = Hand(self.deck)
        self.player_hand2 = None
        self.dealer_hand = Hand(self.deck)
        self.display = Display()
        
        # Moduły
        self.betting = BettingManager(money)
        self.actions = PlayerActions(self)
        self.dealer = Dealer(self.dealer_hand, self.deck, self.player_hand)
        self.split_mode = SplitMode(self)
        
    def display_hands(self, show_dealer=False):
        """Wyświetl ręce gracza i krupiera"""
        self.display.show_hands(self.player_hand, self.dealer_hand, 
                               self.player_hand.calculate_hand_value(), 
                               self.dealer_hand.calculate_hand_value(), 
                               hide_dealer_card=not show_dealer)

    def display_split(self, show_dealer=False):
        """Wyświetl obie ręce po splicie"""
        self.display.show_split_hands(self.player_hand, self.player_hand2, self.dealer_hand, 
                                     self.player_hand.calculate_hand_value(), 
                                     self.player_hand2.calculate_hand_value(), 
                                     self.dealer_hand.calculate_hand_value(), 
                                     hide_dealer_card=not show_dealer)
    
    def gameLoop(self):
        """Główna pętla gry"""
        print(f"Your money: ${self.betting.money}")
        self.betting.place_bet()
        
        while True:
            self.display_hands()
            p_choice = self.actions.get_player_choice()
            
            # Jeśli wybór nie powiódł się (None), powtórz
            if p_choice is None:
                continue
            
            if p_choice == 1:  # Hit
                if self.player_hand.calculate_hand_value() > 21:
                    self.display_hands(show_dealer=True)
                    print("Player busts! Dealer wins!")
                    print(f"You lost ${self.betting.bet}")
                    break
                continue
                
            elif p_choice == 2:  # Stand
                dealer_points = self.dealer.play()
                player_points = self.player_hand.calculate_hand_value()
                self.display_hands(show_dealer=True)
                
                if dealer_points > 21:
                    print("Dealer busts! Player wins!")
                    winnings = self.betting.win()
                    print(f"You won ${self.betting.bet}! Total: ${self.betting.money}")
                elif player_points > 21:
                    print("Player busts! Dealer wins!")
                    print(f"You lost ${self.betting.bet}")
                elif dealer_points > player_points:
                    print("Dealer wins!")
                    print(f"You lost ${self.betting.bet}")
                elif player_points > dealer_points:
                    print("Player wins!")
                    winnings = self.betting.win()
                    print(f"You won ${self.betting.bet}! Total: ${self.betting.money}")
                else:
                    print("It's a draw!")
                    self.betting.push()
                    print(f"Bet returned. Total: ${self.betting.money}")
                break
                
            elif p_choice == 3:  # Split
                split_result = self.actions.split()
                if split_result == 3:
                    # Przy splicie trzeba podwoić stawkę
                    if self.betting.bet > self.betting.money:
                        print(f"Not enough money to split! You need ${self.betting.bet} more.")
                        continue
                    self.betting.money -= self.betting.bet
                    print(f"Additional bet for split: ${self.betting.bet}")
                    print(f"Total bet: ${self.betting.bet * 2}")
                    self.display_split()
                    self.split_mode.play()
                    break
            
            elif p_choice == 4:  # Double down
                # Sprawdź czy gracz ma bust po double down
                if self.player_hand.calculate_hand_value() > 21:
                    self.display_hands(show_dealer=True)
                    print("Player busts! Dealer wins!")
                    print(f"You lost ${self.betting.bet}")
                    break
                # Gracz nie ma bust - dealer gra
                dealer_points = self.dealer.play()
                player_points = self.player_hand.calculate_hand_value()
                self.display_hands(show_dealer=True)
                
                if dealer_points > 21:
                    print("Dealer busts! Player wins!")
                    winnings = self.betting.win()
                    print(f"You won ${self.betting.bet}! Total: ${self.betting.money}")
                elif dealer_points > player_points:
                    print("Dealer wins!")
                    print(f"You lost ${self.betting.bet}")
                elif player_points > dealer_points:
                    print("Player wins!")
                    winnings = self.betting.win()
                    print(f"You won ${self.betting.bet}! Total: ${self.betting.money}")
                else:
                    print("It's a draw!")
                    self.betting.push()
                    print(f"Bet returned. Total: ${self.betting.money}")
                break

    def finish(self):
        """Zakończenie gry"""
        return self.betting.finish()