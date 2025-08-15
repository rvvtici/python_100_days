import random
import os

art = r'''
.------.            _     _            _    _            _    
|A_  _ |.          | |   | |          | |  (_)          | |   
|( \/ ).-----.     | |__ | | __ _  ___| | ___  __ _  ___| | __
| \  /|K /\  |     | '_ \| |/ _' |/ __| |/ / |/ _' |/ __| |/ /
|  \/ | /  \ |     | |_) | | (_| | (__|   <| | (_| | (__|   < 
'-----| \  / |     |_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\
      |  \/ K|                            _/ |                
      '------'                           |__/           
'''

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

def final_score(player_cards, dealer_cards):
    print("  Your final hand: {}, final score: {}". format(player_cards, sum(player_cards)))
    print("  Computer's final hand: {}, final score: {}".format(dealer_cards, sum(dealer_cards)))

def bust_dealer(dealer_cards):
    dealer_card_3 = random.choice(cards)
    dealer_cards.append(dealer_card_3)

def results(player_cards, dealer_cards):
        if (sum(player_cards) > sum(dealer_cards)):                  # player wins
            final_score(player_cards, dealer_cards)
            if sum(player_cards) == 21:                              # player wins (blackjack)
                print("Win with a Blackjack!")
            if sum(player_cards) == 21 and sum(dealer_cards):        # player wins (blackjack)
                print("Draw with dealer. Win with a Blackjack!")
            elif sum(dealer_cards) > 21:                             # player wins (dealer bust)
                print("Opponent went over. You win.")
            else:                                                    # player wins (> dealer)
                print("You win!")
            blackjack()
        elif sum(player_cards) > 21:                                 # player loses (bust)
            final_score(player_cards, dealer_cards)
            print("You went over. You lose.")
            blackjack()
        elif sum(player_cards) < sum(dealer_cards):                  # player loses (< dealer)
            final_score(player_cards, dealer_cards)
            if sum(dealer_cards) > 21:
                print("Opponent went over. You win.")
            else:
                print("You lose")
            blackjack()
        else:                                                        # draw
            final_score(player_cards, dealer_cards)
            print("Draw")
            blackjack()

def blackjack():
    """Roda o jogo inteiro"""
    start = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ")
    if start == "y":
        os.system("cls")
        print(art)

        player_cards = []
        dealer_cards = []

        player_card_1 = random.choice(cards)
        player_card_2 = random.choice(cards)
        player_cards.append(player_card_1)
        player_cards.append(player_card_2)

        dealer_card_1 = random.choice(cards)
        dealer_card_2 = random.choice(cards)
        dealer_cards.append(dealer_card_1)
        dealer_cards.append(dealer_card_2)

        accumulate = True
        while accumulate:
            print("    Your cards: {}, current score: {}".format(player_cards, sum(player_cards)))
            print("    Computer's first card: {}".format(dealer_cards[0]))

            if sum(player_cards) > 21: #bust
                break
            elif sum(player_cards) == 21:
                break
            another_card = input("Type 'y' to get another card, type 'n' to pass: ")
            if another_card == "y":
                player_card_3 = random.choice(cards)
                player_cards.append(player_card_3)
            else:
                break

        while sum(dealer_cards) < 18: #chance de bust do dealer
            bust_dealer(dealer_cards)

        results(player_cards, dealer_cards)
    else:
        return
blackjack()