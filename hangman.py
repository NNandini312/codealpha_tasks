import random
words = ["python", "java", "kotlin", "javascript"]
word = random.choice(words)

guessed_letters = []

for chance in range(10):
 print("Chances left:", 10 - chance)
 guess = input("Guess a letter: ").lower()

 if guess in guessed_letters:
      print("You already guessed that letter!")
      continue
 guessed_letters.append(guess)
 
 displayed_word = ""

 for letter in word:
    if letter in guessed_letters:
        displayed_word += letter + " "
    else:
        displayed_word += "_ "

 print(displayed_word)

 print("Guessed letters:", guessed_letters)


 if len(guess) != 1 or not guess.isalpha():
    print("Please enter only one alphabet letter.")
    continue

 if "_" not in displayed_word:
    print("Congratulations! You guessed the word!")
    break
 
if "_" in displayed_word:
     print("Game Over!")
     print("The word was:", word)
again = input("Play again? (y/n): ").lower()
if again == "y":
    print("Starting a new game...")
else:
    print("Thanks for playing!")
