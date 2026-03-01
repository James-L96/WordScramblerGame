import random
from words import words
#Word bank
#World scramble
#Play game

class WordScrambleGame:

    def __init__(self):
        self.reset()
    
    def reset(self):
        # re-initializes all variables for a new game
        self.score = 0
        self.guesses = []
        self.correct = []
        self.available_words = words.copy() # Fresh copy

    def word_randomizer(self): #randomize the word
        original = random.choice(self.available_words) #Picks a random word
        self.available_words.remove(original) #Removes it from being used again
        scrambled_list = list(original)
        random.shuffle(scrambled_list)
        scrambled = ''.join(scrambled_list)
        return original, scrambled 
    
    def is_valid_guess(self, guess):#check if guess is valid
        if guess in self.guesses or len(guess) != 5:
            print('Invalid guess! Either used or not 5 letters.')
            return False
        else:
            self.guesses.append(guess)
            return True
    
    def play_game(self):
        for round_num in range(5):
            original, scrambled = self.word_randomizer()
            print(scrambled)
            self.guesses = [] #reset guesses for each round
            guess = input(f'Round {round_num + 1}. Your guess: ').lower().strip()
            while not self.is_valid_guess(guess):
                guess = input(f'Round {round_num + 1}. Your guess: ').lower().strip() # increment the round
            if guess == original:
                print('That is correct!')
                self.score += 1 # add point for guessed word
                print(f'You have {self.score} point!')
                self.correct.append(original) 
            else:
                print(f'Sorry, the word was {original}')
            
            #Trigger the repr
        print(self)
    
    #After all rounds
    def __repr__(self):
        return (f"'\n --- Final Results ---')\n"
        f'Game over! You scored {self.score} out of {len(words)}!\n'
        f"Words guessed correctly: {', '.join(self.correct)}")


game = WordScrambleGame()
game.play_game()


