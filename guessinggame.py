import numpy as np
import json

class GuessingGame:

    count = 0
    hanging = 0

    def __init__(self, word, json_list = []):
        self.word = word
        self.json_list = json_list

    def hang_man(self):
        guess = input("Name a letter: ")
        if guess.isalpha() and len(guess) == 1:
            if guess in self.word and guess != "":
                self.count += 1
                return [guess, True]
            else:
                print("No, try another letter.")
                self.hanging += 1
                return [guess, False]
        else:
            print("Invalid Input. Try Again.")
            return [guess, False]
        
    def last_first_countries_and_cities(self):
        guess = input(f"Pick a country or city which first letter is the same as the last letter of {self.word}")
        if guess.isalpha():
            if guess[0] == self.word[-1]:
                pass
        else:
            print("Invalid Input. Try Again.")
#Player 1 input
while True:
    word = input("I am going to type a word with 10 letters, and you try to guess it: ")
    if word.isalpha() and len(word) == 10:
        print(f"It has {len(word)} letters")
        gg = GuessingGame(word.lower())
        while True:
            guess = gg.hang_man()
            if guess[1] == True:
                ind = gg.word.index(guess[0])
                print(f"Yes, that letter is in there, on spot {ind + 1}")
                gg.word = gg.word[:ind] + " " + gg.word[ind + 1:]
                if gg.count >= len(word):
                    print(f"You are right, the word is {word.lower()}")
                    break
            else:
                if gg.hanging == 10:
                    print("You Lost.")
                    break
    else:
        print("Invalid Input. Try Again.")



