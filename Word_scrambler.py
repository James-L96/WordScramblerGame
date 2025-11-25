import random
#Word bank
#World scramble
#Play game

class WordScrambleGame:

    words = [
        'dimly', 'eagle', 'fibro', 'rowed', 'aware', 'urged'
        ]
    
    def __init__(self):
        self.score = 0
        self.guesses = []
        self.correct = []
        self.available_words = self.words.copy()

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
        for round_num in range(len(self.words)):
            original, scrambled = self.word_randomizer()
            print(scrambled)
            guess = input(f'Round {round_num + 1}. Your guess: ')
            self.guesses = [] #reset guesses for each round
            while not self.is_valid_guess(guess):
                guess = input(f'Round {round_num + 1}. Your guess: ') # increment the round
            if guess == original:
                print('That is correct!')
                self.score += 1 # add point for guessed word
                print(f'You have {self.score} point!')
                self.correct.append(original) 
            else:
                print(f'Sorry, the cord was{original}')
                continue
    #After all rounds
        print('\n --- Final Results ---')
        print(f'Game over! You scored {self.score} out of {len(self.words)}!')
        print(f"Words guessed correctly: {', '.join(self.correct)}")


game = WordScrambleGame()
game.play_game()


