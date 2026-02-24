#from guessinggame import GuessingGame
import json

def load_countries():
    with open("countries_with_capitals.json", "r") as f:
        countries = json.load(f)["countries"]
    return countries

def get_country_capital(ctry):
    country = ctry.get("country")
    capital = ctry.get("capital")
    cc = [country, capital]
    return cc

def last_first_countries_and_cities(word, guessed_countries_capitals):
    guess = input(f"Pick a country or city which first letter is the same as the last letter of {word}: ")
    if guess[0].lower() == word[-1].lower() and (guess in countries or guess in capitals) and guess not in guessed_countries_capitals:
        print("That's a good one!")
        guessed_countries_capitals.append(guess)
        return guess
    else:
        print("Invalid Input. Try Again.")
        return word

countries_full = load_countries()
countries = []; capitals = []; guessed_countries_capitals = []
for country in countries_full:
    cc = get_country_capital(country)
    countries.append(cc[0]); capitals.append(cc[1])

while True:
    word = input("This is the first word I will start the game with: ")
    if word in countries or word in capitals:     
        guessed_countries_capitals.append(word)         
        break
    else:
        print("Invalid Input. Try Again.")
while True:
    new_word = last_first_countries_and_cities(word, guessed_countries_capitals)
    word = new_word
