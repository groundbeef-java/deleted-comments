import random, functions, suits
from suits import Diamonds, Clubs, Hearts, Spades

suits_list = [suits.Diamonds, suits.Clubs, suits.Hearts, suits.Spades]
deck = [card for suit in suits_list for card in suit]

# Constants
BLACKJACK = 21
MIN_STAND_VALUE = 17 

answer = input("Do you wanna play blackjack? (Y/N) ")
if answer.lower() ==  "n" or answer.lower() == "no" or answer.lower() == "2":
    print("\nGoodbye")

elif answer.lower() == "y" or answer.lower() == "yes" or answer.lower() == "1":
    # Drawing Player's and Dealer's first card
    player_hand = [suits.draw_card(deck)]
    dealer_hand = [suits.draw_card(deck)]

    # Drawing Player's and Dealer's second card
    player_hand.append(suits.draw_card(deck))
    dealer_hand.append(suits.draw_card(deck))

    #Player's total hand value  TODO FIX
    # player_total_value = 0
    # for i in range(len(player_hand)):
    #     player_total_value += player_hand[i].value[0]
    player_total_value = suits.calculate_value(player_hand)
    dealer_total_value = suits.calculate_value(dealer_hand)

    # Dealer's total hand value     TODO FIX   
    dealer_total_value = 0
    for i in range(len(dealer_hand)):
        dealer_total_value += dealer_hand[i].value[0]
    
    dealer_info = f"\nDealer's Card: {dealer_hand[0].value[1]} ({dealer_hand[0].value[0]})"
    print(dealer_info)
    
    # Print the value of the dealer's FIRST CARD
    print(f"Dealer's Value: {dealer_hand[0].value[0]}")

    # Print the Player's info
    functions.print_player_info(player_hand, player_total_value)
    
    # Declare the state of the game
    is_over = False

    # Blackjack conditions
    if player_total_value == BLACKJACK and dealer_total_value == BLACKJACK:
        is_over = True
        print("\nYa'll tied")
        functions.print_player_info(player_hand, player_total_value)
        print("\nIT'S A PUSH")

    elif player_total_value == BLACKJACK and dealer_total_value < BLACKJACK:
        is_over = True
        print("\nBLACKJACK! YOU WIN HOE")
        functions.print_dealer_info(dealer_hand, dealer_total_value)
        print("\nYOU WIN! CONGRATS DUMBASS!")

    elif player_total_value != BLACKJACK and dealer_total_value == BLACKJACK:
        is_over = True
        print("\nDEALER'S BLACJACK! YOU LOSE BITCH")
        functions.print_dealer_info(dealer_hand, dealer_total_value)
        print("\nYOU LOSE BITCH! ROT IN HELL!")

    while not is_over:
        stand_or_hit = input("\n1. Stand\t2. Hit\nYour answer: ")
        
        # if players STANDS
        if stand_or_hit.lower() == "1" or stand_or_hit.lower() == "stand":
            is_over = True
            functions.print_dealer_info(dealer_hand, dealer_total_value)
            
            if dealer_total_value > player_total_value:
                if dealer_total_value == BLACKJACK:
                    print("\nDEALER'S BLACKJACK BITCH!\nYOU SUCK")
                print("\nYOU SUCK ASS!")
            elif dealer_total_value == player_total_value and dealer_total_value > MIN_STAND_VALUE:
                print("\nIT'S A PUSH")
            else:
                while dealer_total_value <= player_total_value and dealer_total_value < MIN_STAND_VALUE:
                    print("\nDEALER'S DRAWING")
                    dealer_new_card = suits.draw_card(deck)
                    dealer_hand.append(dealer_new_card)
                    
                    print(f"\nCard: {dealer_new_card.value[1]} {dealer_new_card.value[0]}")
                    # dealer_total_value += dealer_new_card.value[0]
                    # dealer_total_value = suits.calculate_value(dealer_new_card.value[0], dealer_hand, dealer_total_value)
                    dealer_total_value = suits.calculate_value(dealer_hand)
                    print(f"New Dealer Value: {dealer_total_value}")

                functions.print_dealer_info(dealer_hand, dealer_total_value)

                if dealer_total_value > BLACKJACK:
                    print("\nDEALER BUSTS\nLET'S GOOOOOO")
                elif dealer_total_value > player_total_value:
                    print("\nGET GOOD MY GUY")
                elif dealer_total_value == player_total_value:
                    print("\nIT'S A PUSH")
                else:
                    print("\nYOU WIN! YAYYYY")

        # if Player is hitting
        elif stand_or_hit.lower() == "2" or stand_or_hit.lower() == "hit":
            print("\nYou're Hitting")

            player_new_card = suits.draw_card(deck)
            player_hand.append(player_new_card)
            # player_total_value += player_new_card.value[0]
            # player_total_value = suits.calculate_value(player_new_card.value[0], player_hand, player_total_value)
            player_total_value = suits.calculate_value(player_hand)

            # Printing dealer's info
            dealer_info = f"\nDealer's Hand: {dealer_hand[0].value[1]} ({dealer_hand[0].value[0]})"
            print(dealer_info)
            print(f"Dealers Value: {dealer_hand[0].value[0]}")

            # Printing player's info
            functions.print_player_info(player_hand, player_total_value)

            if player_total_value > BLACKJACK:
                is_over = True
                print("\nYOU BUSTED ALL OVER ME. AHH.")

                functions.print_dealer_info(dealer_hand, dealer_total_value)
                print("\nYOU LOSE BITCH! ROT IN HELL!")
        
        else:
            print("\nWRONG INPUT BITCH! TRY AGAIN! BITCH!")