import random

def create_deck():
    spades = ['s2','s3','s4','s5','s6','s7','s8','s9','s10','sJ','sQ','sK','sA']
    hearts = ['h2','h3','h4','h5','h6','h7','h8','h9','h10','hJ','hQ','hK','hA']
    diamonds = ['d2','d3','d4','d5','d6','d7','d8','d9','d10','dJ','dQ','dK','dA']
    clubs = ['c2','c3','c4','c5','c6','c7','c8','c9','c10','cJ','cQ','cK','cA']
    deck = spades + hearts + diamonds + clubs
    random.shuffle(deck)
    return deck

def deal(deck, player, cards: int):
    for _ in range(cards):
        player.append(deck.pop())
    return player

def calculate_hand_value(hand):
    value = 0
    aces = 0
    for card in hand:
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
