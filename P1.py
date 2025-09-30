import p1_random as p1
rng = p1.P1Random()

game_num = 0
player_win = 0
dealer_win = 0
game_ties = 0
in_progress = True

#function to covert card numbers to names
def get_card_name(card):
    if card == 1:
        return "ACE"
    elif card == 11:
        return "JACK"
    elif card == 12:
        return "QUEEN"
    elif card == 13:
        return "KING"
    else:
        return str(card)

while in_progress:
    game_num += 1
    print(f"\nSTART GAME #{game_num}")
    card = rng.next_int(13) + 1   #(0-12)
    if card <=10:
        hand = card
    else:
        hand = 10
    card_name = get_card_name(card)
    print(f"\nYour card is a {card_name}!")
    print(f"Your hand is: {hand}")
    while True:
        choice = str(input("\n1. Get another card\n2. Hold hand\n3. Print statistics\n4. Exit\n\nChoose an option: "))
        if choice == "1":
            card = rng.next_int(13) + 1
            if card == 1:
                hand += 1
                print(f"Your card is a ACE!")
                print(f"Your hand is: {hand}")
            elif 2<= card <= 10:
                hand += card
                print(f"Your card is a {card}!")
                print(f"Your hand is: {hand}")
            elif card == 11:
                hand += 10
                print(f"Your card is a JACK!")
                print(f"Your hand is: {hand}")
            elif card == 12:
                hand += 10
                print(f"Your card is a QUEEN!")
                print(f"Your hand is: {hand}")
            elif card == 13:
                hand += 10
                print(f"\nYour card is a KING!")
                print(f"Your hand is: {hand}")

            if hand==21:
                player_win += 1
                print("\nBLACKJACK! You win!")
                break
            elif hand>21:
                dealer_win += 1
                print(f"\nYou exceeded 21! You lose.")
                break

        elif choice == "2":
            #dealers draw
            dealers_hand = rng.next_int(11) + 16
            print(f"Dealer's hand: {dealers_hand}")
            print(f"Your hand is: {hand}")
            if dealers_hand == 21:
                dealer_win += 1
                print(f"\nDealer wins!")
                break
            elif dealers_hand > 21:
                player_win += 1
                print(f"\nYou win!")
                break
            elif hand == dealers_hand:
                print(f"\nIt's a tie! No one wins!")
                game_ties += 1
                break
            elif hand > dealers_hand:
                player_win += 1
                print(f"\nYou win!")
                break
            elif dealers_hand > hand:
                dealer_win += 1
                print(f"\nDealer wins!")
                break


        elif choice == "3":
            percent = player_win/(game_num-1)*100
            print(f"\nNumber of Player wins: {player_win}")
            print(f"Number of Dealer wins: {dealer_win}")
            print(f"Number of tie games: {game_ties}")
            print(f"Total # of games played is: {game_num-1}")
            print(f"Percentage of Player wins: {percent:.1f}%")


        elif choice == "4":
            in_progress = False
            break
        else:
            print("Invalid input!\nPlease enter an integer value between 1 and 4.")
            continue



