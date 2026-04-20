# Project 2 — Number Guessing Game
# Author: Muhammed Emin Kalkan


import random  # rasgele sayı üretmek için modülü içeri alır


print("Choose difficulty: (1) Easy 1-10  (2) Medium 1-50  (3) Hard 1-100") 
# Kullanıcıdan zorluk seviyesini seçmesini ister
while True: # kullanucu doğru bir seçim yapana kadar döngü devam eder
            

    level = input("Select difficulty (1/2/3): ").strip()
    
    # kullanıcının girdiği değeri alır ve strip(), baştaki/sondaki boşlukları temizler.
# Get the input and clean up any leading/trailing spaces using strip()

    if level == "1":
        low, high = 1, 10
        # Exit the loop once a valid choice is made
        break # geçerli seçim yapıldıktan sonra döngüden çıkar
    elif level == "2":
        low, high = 1, 50
        break
    elif level == "3":
        low, high = 1, 100
        break
    else:
        print("Invalid choice. Please enter 1, 2, or 3.")
# Pick a secret random number within the chosen range
secret = random.randint(low, high) #gizli sayı seçilir "randint" alt ve üst sınırı dahil eder

guesses = 0 ## Set up a counter to track the number of guesses

prompt = f"Guess a number between {low} and {high}: "

while True:
    raw = input(prompt).strip()
    #Ensure the input is an actual number to prevent crashes

    # Geçerli sayı kontrolü
    try:
        guess = int(raw)
    except ValueError:
        prompt = "Please enter a valid integer: "
        continue

    # Aralık kontrolü
    # Range Check: Ensure the guess is within the allowed limits
    if guess < low or guess > high:

        #We are not executing a command; we are merely formatting a string and storing it in memory for later use."
        prompt = f"Please enter a number between {low} and {high}: "
        #bilgisayara bir iş yaptırmıyoruz, sadece ileride yapacağı bir 
        #iş için kullanacağı metni özenle hazırlayıp bir rafa kaldırıyoruz.
        continue

    guesses += 1

    # Compare the user's guess to the secret number
    if guess < secret:
        prompt = "Too low! Try again: "
    elif guess > secret:
        prompt = "Too high! Try again: "
    else:
        break

print(f"Correct! You got it in {guesses} guesses.")
