#README:
#I apologize if you see my mistakes in writing 
#English since I live in Russia and I am only 13 years old)
#you can change the code, but please!!! I need to understand what is 
#written in this code. If you succeed, please write the code in
#a way that is most understandable and less confusing. 
#Thank you in advance. Also, if you are from Russia, you can write 
#explanations and so on in Russian.

#License
#idk, i don't need it


import random

# List of words
words = ["apple", "pear", "banan", "station", "zombie", "mouse", "homework", "russia", "england", "america", "eye", "briefcase", "football", "necktie", "bad"]

def display_hangman(attempts):
    stages = [
        """
           -----
           |   |
               |
               |
               |
               |
        ________
        """,
        """
           -----
           |   |
           O   |
               |
               |
               |
        ________
        """,
        """
           -----
           |   |
           O   |
           |   |
               |
               |
        ________
        """,
        """
           -----
           |   |
           O   |
          /|   |
               |
               |
        ________
        """,
        """
           -----
           |   |
           O   |
          /|\  |
               |
               |
        ________
        """,
        """
           -----
           |   |
           O   |
          /|\  |
          /    |
               |
        ________
        """,
        """
           -----
           |   |
           O   |
          /|\  |
          / \  |
               |
        ________
        """
    ]
    return stages[attempts]

def play_game():
    word_to_guess = random.choice(words)
    guessed_letters = []
    attempts_left = len(display_hangman(0)) - 1  # Количество попыток равно количеству стадий рисунка
    
    while True:
        print("\n")
        print(" ".join([letter if letter in guessed_letters else "_" for letter in word_to_guess]))
        
        guess = input(f"\nTry to guess the letter({attempts_left} attempt remained): ").lower()
        
        if guess.isalpha() and len(guess) == 1:
            if guess in guessed_letters:
                print("You try this letter")
            elif guess not in word_to_guess:
                attempts_left -= 1
                guessed_letters.append(guess)
                print(display_hangman(len(display_hangman(0)) - 1 - attempts_left))
                
                if attempts_left == 0:
                    print("You lose!")
                    break
            else:
                guessed_letters.append(guess)
            
            if all(letter in guessed_letters for letter in word_to_guess):
                print("Congratulations, you win")
                break
        else:
            print("Invalid input. Try again.")

while True:
    play_game()
    again = input("Do u want to play again? (yes or no)")
    if again.lower() != 'yes':
        break