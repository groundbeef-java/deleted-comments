import random

def print_player_info(player_hand, player_total_value):
    player_info = "\nYour Cards: "
    for card in player_hand:
        last_index = len(player_hand) - 1
        if card == player_hand[last_index]:
            player_info += f"{card.value[1]} ({card.value[0]})"
        else:
            player_info += f"{card.value[1]} ({card.value[0]}), "

    print(player_info)
    print(f"Player's Value: {player_total_value}")

def print_dealer_info(dealer_hand, dealer_total_value):
    dealer_info = "\nDealer's Hand: "
    for card in dealer_hand:
        last_index = len(dealer_hand) - 1
        if card == dealer_hand[last_index]:
            dealer_info += f"{card.value[1]} ({card.value[0]})"
        else:
            dealer_info += f"{card.value[1]} ({card.value[0]}), "
    print(dealer_info)
    print(f"Dealer's Value: {dealer_total_value}")