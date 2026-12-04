import random

def deal_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card = random.choice(cards)
    return card

def calculate_score(cards):
    if sum(cards) == 21 and len(cards) == 2:
        return 0
    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)
    return sum(cards)

def compare(u_score, c_score):
    if c_score == u_score:
        return "It's a draw!"
    elif c_score == 0:
        return "Computer hits blackjack, you lose!"
    elif u_score == 0:
        return "You hit blackjack, you win!"
    elif u_score > 21:
        return "You busted! You lose."
    elif c_score > 21:
        return "Computer busted! You win!"
    elif c_score > u_score:
        return "Computer wins. :("
    elif u_score > c_score:
        return "You win! :)"
    else:
        return "You lose, shoot!"

def play_game():
    user_cards = []
    computer_cards = []
    user_score = -1
    computer_score = -1
    game_progress = False

    for _ in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    while not game_progress:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)
        print(f"Your cards: {user_cards}, current score: {user_score}")
        print(f"Computer's first card: {computer_cards[0]}")

        if user_score == 0 or computer_score == 0 or user_score > 21:
            game_progress = True
        else:
          user_should_deal = input("Do you want to draw another card? Type 'y' for yes or 'n' to pass: ").lower()
          if user_should_deal == 'y':
              user_cards.append(deal_card())
          else:
              game_progress = True

    while computer_score < 17 and computer_cards != 0:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)

    print(f"\nYour final hand was {user_cards}, final score is {user_score}.\n")
    print(f"Computer's final hand was {computer_cards}, final score is {computer_score}.\n")
    print(compare(user_score, computer_score))

while input("Do you want to play a game of Blackjack? Type 'y' or 'n': ") == 'y':
    play_game()