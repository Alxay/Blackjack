from hand import Hand
from deck import Deck
from display import Display


class Game:
    def __init__(self,money=100):
        self.deck = Deck()
        self.player_hand = Hand(self.deck)
        self.player_hand2 = None
        self.dealer_hand = Hand(self.deck)
        self.display = Display()
        self.money = money
        self.bet = 0
        

    def hit(self, hand=None):
        print("You chose to hit.")
        if hand is None:
            hand = self.player_hand
        else:
            hand = self.player_hand2
        self.deck.deal(hand.cards, 1)
        return 1


    def stand(self):
        print("You stand.")
        return 2
    
    def place_bet(self):
        while True:
            try:
                bet = int(input("Place your bet: $"))
                if bet <= 0:
                    print("Bet must be greater than 0!")
                elif bet > self.money:
                    print(f"You don't have enough money! You have ${self.money}")
                else:
                    self.bet = bet
                    self.money -= bet
                    print(f"Bet placed: ${bet}")
                    print(f"Remaining money: ${self.money}")
                    return
            except ValueError:
                print("Please enter a valid number!")

    def split(self):
        if len(self.player_hand.cards) == 2:
            r0 = self.player_hand.cards[0][1:]
            r1 = self.player_hand.cards[1][1:]
            ten_values = {'10', 'J', 'Q', 'K'}
            if r0 == r1:
                print("You chose to split.")
                new_hand = self.player_hand.split(self.deck)
                self.player_hand2 = new_hand
                return 3
            elif r0 in ten_values and r1 in ten_values:
                print("You chose to split.")
                new_hand = self.player_hand.split(self.deck)
                self.player_hand2 = new_hand
                return 3
        
        print("You cannot split this hand.")
        return None

    def player_choice(self):
        if self.player_hand.calculate_hand_value() >= 21:
            return 2
        
        try:
            if not self.dealer_Ace():
                move = int(input("What do you want to do? (1 - hit, 2 - stand, 3 - split, 4 - double down): ")) #TODO double down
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
            self.double_down()
            return 4
        elif move == 5:
            self.insurance()
            return 5
        return 2
    
    def dealer_Ace(self):
        if self.dealer_hand.cards[0][1:] == 'A':
            return 1
    
    def insurance(self):
        insurance_bet = self.bet / 2
        if insurance_bet > self.money:
            print(f"Not enough money for insurance! You need ${insurance_bet} more.")
            return
        self.money -= insurance_bet
        print(f"Insurance bet placed: ${insurance_bet}")
        print(f"Remaining money: ${self.money}")
        # Sprawdź pełną wartość ręki krupiera (bez dealer=True)
        if self.dealer_hand.calculate_hand_value() == 21:
            print("Dealer has blackjack! Insurance pays 2:1.")
            winnings = insurance_bet * 3  # Zwrot stawki + 2x wygrana
            self.money += winnings
            print(f"You won ${insurance_bet * 2}! Total: ${self.money}")
        else:
            print("Dealer does not have blackjack. You lose the insurance bet.")

    def double_down(self):
        if self.bet > self.money:
            print(f"Not enough money to double down! You need ${self.bet} more.")
            return
        self.money -= self.bet
        self.bet *= 2
        print(f"Bet doubled to: ${self.bet}")
        print(f"Remaining money: ${self.money}")
        self.hit()
        self.stand()
        return 1

    def dealer_choice(self):
        while self.dealer_hand.calculate_hand_value() < self.player_hand.calculate_hand_value():
            self.deck.deal(self.dealer_hand.cards, 1)
        return self.dealer_hand.calculate_hand_value()

    def display_hands(self, show_dealer=False):
        self.display.show_hands(self.player_hand, self.dealer_hand, self.player_hand.calculate_hand_value(), self.dealer_hand.calculate_hand_value(), hide_dealer_card=not show_dealer)

    def display_split(self, show_dealer=False):
        self.display.show_split_hands(self.player_hand, self.player_hand2, self.dealer_hand, self.player_hand.calculate_hand_value(), self.player_hand2.calculate_hand_value(), self.dealer_hand.calculate_hand_value(), hide_dealer_card=not show_dealer)

    def split_choice(self):
        if self.player_hand2.calculate_hand_value() >= 21:
            return 2
        
        try:
            move = int(input("What do you want to do? (1 - hit, 2 - stand): ")) 
        except ValueError:
            print("That choice doesn't exist.")
            return None

        if move not in (1, 2):
            print("That choice doesn't exist.")
            return None
        elif move == 1:
            self.hit(self.player_hand2)
            return 1
        elif move == 2:
            self.stand()
            return 2
        return 2
    
    def gameLoop(self):
        print(f"Your money: ${self.money}")
        self.place_bet()
        
        while True:
            self.display_hands()
            p_choice = self.player_choice()
            if p_choice == 1:
                # Sprawdź czy gracz nie przekroczył 21 po hit
                if self.player_hand.calculate_hand_value() > 21:
                    self.display_hands(show_dealer=True)
                    print("Player busts! Dealer wins!")
                    print(f"You lost ${self.bet}")
                    break
                continue
            elif p_choice == 2:
                dealer_points = self.dealer_choice()
                player_points = self.player_hand.calculate_hand_value()
                self.display_hands(show_dealer=True)
                
                if dealer_points > 21:
                    print("Dealer busts! Player wins!")
                    winnings = self.bet * 2
                    self.money += winnings
                    print(f"You won ${self.bet}! Total: ${self.money}")
                elif player_points > 21:
                    print("Player busts! Dealer wins!")
                    print(f"You lost ${self.bet}")
                elif dealer_points > player_points:
                    print("Dealer wins!")
                    print(f"You lost ${self.bet}")
                elif player_points > dealer_points:
                    print("Player wins!")
                    winnings = self.bet * 2
                    self.money += winnings
                    print(f"You won ${self.bet}! Total: ${self.money}")
                else:
                    print("It's a draw!")
                    self.money += self.bet
                    print(f"Bet returned. Total: ${self.money}")
                
                
                break
            elif p_choice == 3:
                split_result = self.split()
                if split_result == 3:
                    # Przy splicie trzeba podwoić stawkę
                    if self.bet > self.money:
                        print(f"Not enough money to split! You need ${self.bet} more.")
                        continue
                    self.money -= self.bet
                    print(f"Additional bet for split: ${self.bet}")
                    print(f"Total bet: ${self.bet * 2}")
                    self.display_split()
                    self.split_game_loop()
                    break
        
    def split_game_loop(self):
        # Gra dla pierwszej ręki
        print("\n=== Playing first hand ===")
        while True:
            self.display_split()
            if self.player_hand.calculate_hand_value() >= 21:
                break
            
            try:
                move = int(input("First hand - What do you want to do? (1 - hit, 2 - stand): "))
            except ValueError:
                print("That choice doesn't exist.")
                continue
            
            if move not in (1, 2):
                print("That choice doesn't exist.")
                continue
            elif move == 1:
                print("You chose to hit.")
                self.deck.deal(self.player_hand.cards, 1)
                if self.player_hand.calculate_hand_value() > 21:
                    break
            elif move == 2:
                print("You stand.")
                break
        
        # Gra dla drugiej ręki
        print("\n=== Playing second hand ===")
        while True:
            self.display_split()
            if self.player_hand2.calculate_hand_value() >= 21:
                break
            
            try:
                move = int(input("Second hand - What do you want to do? (1 - hit, 2 - stand): "))
            except ValueError:
                print("That choice doesn't exist.")
                continue
            
            if move not in (1, 2):
                print("That choice doesn't exist.")
                continue
            elif move == 1:
                print("You chose to hit.")
                self.deck.deal(self.player_hand2.cards, 1)
                if self.player_hand2.calculate_hand_value() > 21:
                    break
            elif move == 2:
                print("You stand.")
                break
        
        # Krupier gra
        dealer_points = self.dealer_choice()
        player1_points = self.player_hand.calculate_hand_value()
        player2_points = self.player_hand2.calculate_hand_value()
        
        print("\n=== Results ===")
        self.display_split(show_dealer=True)
        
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
                self.money += self.bet
        
        # Wypłata wygranych
        if wins > 0:
            winnings = wins * self.bet * 2
            self.money += winnings
            print(f"\nYou won ${wins * self.bet} from {wins} hand(s)! Total: ${self.money}")
        else:
            print(f"\nYou lost ${self.bet * 2}. Total: ${self.money}")

    def finish(self):
        print(f"\n=== Game Over ===")
        print(f"Final money: ${self.money}")
        if self.money <= 0:
            print("You're out of money!")
        return self.money