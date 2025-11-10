from game import Game

def main():
    game = Game()
    game.gameLoop()
    money = game.finish()
    while True:
        if money <= 0:
            print("You are out of money! Game over.")
            break
        play_again = input("Do you want to play again? (y/n): ")
        if play_again.lower() == 'y':
            game = Game(money=money)
            game.gameLoop()
            money = game.finish()
        elif play_again.lower() == 'n':
            print("Thanks for playing!")
            break
        else:
            print("Invalid input. Please enter 'y' or 'n'.")

if __name__ == "__main__":
    main()


