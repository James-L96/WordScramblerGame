import random
from colorama import Fore, Style, init
import pathlib
WORDLIST = pathlib.Path("Word_scrambler.txt")
try:
    words = [
    word.upper()
    for word in WORDLIST.read_text(encoding="utf-8").strip().split()
    ]
    if not words:
        raise ValueError("Empty file.")
except (FileNotFoundError, ValueError):
    print("File not found! Using fallback words!")
    #Fallback words in case of error
    words = ["APPLE", "BANJO", "CANDY", "DREAM", "EAGLE"] 

init(autoreset=True)

WORD_LENGTH = 5
NUM_ROUNDS = 5

class WordScrambleGame:

    def __init__(self, word_list):
        self.word_list = word_list
        self.reset()
    
    def reset(self):
        # re-initializes all variables for a new game
        self.score = 0
        self.target = random.choice(words)
        self.guesses = []
        self.correct = []
        self.available_words = self.word_list.copy() # Fresh copy

    def word_randomizer(self): #randomize the word
        original = random.choice(self.available_words) #Picks a random word
        self.available_words.remove(original) #Removes it from being used again
        scrambled_list = list(original)
        random.shuffle(scrambled_list)
        scrambled = ''.join(scrambled_list)
        return original, scrambled 
    
    def is_valid_guess(self, guess):#check if guess is valid
        if (guess in self.guesses or len(guess) != WORD_LENGTH or not guess.isalpha()):
            print('Invalid guess! Either used or not 5 letters.')
            return False
        else:
            self.guesses.append(guess)
            return True
    
    def get_visual_feedback(self, guess, target):
        result = [None]* WORD_LENGTH
        target_chars = list(target)

        # First Pass: Find Green (Correct position)
        for i in range(WORD_LENGTH):
            if guess[i] == target[i]:
                result[i] = f"{Fore.GREEN}{guess[i].upper()}{Style.RESET_ALL}"
                target_chars[i] = None # Mark as 'consumed'
        
        # Second Pass: Find Yellow (Wrong position) or Gray
        for i in range(5):
            if result[i] is not None:
                continue
            
            if guess[i] in target_chars:
                result[i] = f"{Fore.YELLOW}{guess[i].upper()}{Style.RESET_ALL}"
                # Remove only ONE instance of the letter from target
                target_chars[target_chars.index(guess[i])] = None 
            else:
                result[i] = f"{Style.DIM}{guess[i].upper()}{Style.RESET_ALL}"
                
        return " ".join(result)
    
    def play_game(self):
        for round_num in range(NUM_ROUNDS):
            original, scrambled = self.word_randomizer()
            print(scrambled)
            self.guesses = [] #reset guesses for each round
            guess = input(f'Round {round_num + 1}. Your guess: ').upper().strip()
            
            attempts = 0
            while not self.is_valid_guess(guess):
                attempts += 1
                if attempts > 5:
                    print("Too many invalid guesses. Skipping.")
                    break
                guess = input(f'Round {round_num + 1}. Your guess: ').upper().strip() # increment the round
            
            print(f"Result: {self.get_visual_feedback(guess, original)}")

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
    def __str__(self):
        return (f"'\n{Fore.MAGENTA} --- Final Results ---')\n"
        f'Game over! You scored {self.score} out of {len(words)}!\n'
        f"Words guessed correctly: {', '.join(self.correct)}")

#Main guard
if __name__ == "__main__":
    game = WordScrambleGame(words)
    game.play_game()

