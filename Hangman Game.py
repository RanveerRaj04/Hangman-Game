import random

words = ["apple", "banana", "coconut", "pineapple", "mango"]

hangman_art = {0: ("   ",
                   "   ",
                   "   "),
               1: (" O ",
                   "   ",
                   "   "),
               2: (" O ",
                   " | ",
                   "   "),
               3: (" O ",
                   "/| ",
                   "   "),
               4: (" O ",
                   "/|\\ ",
                   "   "),
               5: (" O ",
                   "/|\\",
                   "/  "),
               6: (" O ",
                   "/|\\ ",
                   "/ \\ "), }


def display_man(wrong_guesses):
    for line in hangman_art[wrong_guesses]:
        print(line)


def display_hint(hint):
    print(" ".join(hint))


def display_answer(answer):
    print(" ".join(answer))

def main():
    answer = random.choice(words)
    hint = "_" * len(answer)
    wrong_guesses = 0
    guessed_letters = set()
    is_running = True

    while is_running:
        display_man(wrong_guesses)
        display_hint(hint)
        guess = input("Guess a letter :").lower()

        if guess.isalpha() and len(guess)==1:
            if guess in answer:
                for i in range(len(answer)):
                     if answer[i] == guess:
                         hint = hint[0:i] + f"{guess}" + hint[i + 1:]
            else:
                wrong_guesses+=1

        else:
            print("Invalid input")
            print("Your input should be of single character and should only contain english alphabet")
            continue

        if "_" not in hint:
            is_running = False
            display_hint(hint)
            print("Hurrah!! , you won")


        elif wrong_guesses==6:
            display_man(wrong_guesses)
            print("You lose")
            print("GAME OVER")
            is_running=False
            print("Correct answer was :")
            display_answer(answer)

if __name__=="__main__":
    main()