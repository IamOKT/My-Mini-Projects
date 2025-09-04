import random

number =  random.randint(1, 100)
attempts = 0
max_attempts = 7
print("Guess the number between 1 and 100, \nYou have 7 attempts!")
while attempts < max_attempts:
    try:
        guess = int(input(f"Attempt {attempts+1}: Enter your guess: "))
        attempts += 1
        if guess == number:
            print("🎉 Correct! You guessed right!")
            break
        elif guess < number:
            print("📉 Too low!")
        else:
            print("📈 Too high!.")
    except ValueError:
        print("❌ Please enter a valid integer.")

if attempts == max_attempts:
    print(f"😞 You've used all your attempts! The number was {number}.")