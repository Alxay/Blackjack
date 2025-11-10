class BettingManager:
    """Zarządza zakładami i pieniędzmi gracza"""
    
    def __init__(self, initial_money=100):
        self.money = initial_money
        self.bet = 0
    
    def place_bet(self):
        """Pozwala graczowi postawić zakład"""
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
    
    def win(self, multiplier=2):
        """Wypłata wygranej (domyślnie 2x stawka)"""
        winnings = self.bet * multiplier
        self.money += winnings
        return winnings
    
    def lose(self):
        """Przegrana - nic nie zwracamy"""
        return 0
    
    def push(self):
        """Remis - zwrot stawki"""
        self.money += self.bet
        return self.bet
    
    def finish(self):
        """Podsumowanie gry"""
        print(f"\n=== Game Over ===")
        print(f"Final money: ${self.money}")
        if self.money <= 0:
            print("You're out of money!")
        return self.money
