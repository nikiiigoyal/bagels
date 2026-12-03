import random
secret_num = ''.join(random.sample('0123456789', 3))

attempt = 0
while attempt < 10:
    guess = input(f"Attempt {attempt + 1}/10: ")
    if len(guess) != 3 or len(set(guess)) != 3 or not guess.isdigit():
        print("Please enter exactly three-differnt digits number.")
        continue
    attempt += 1
    clues = []



    for i in range(len(secret_num)):
        if guess[i] == secret_num[i]:
            clues.append("fermi")
        elif guess[i] in secret_num:
            clues.append("pico")
  
    if guess == secret_num:
       print("You won!")
       break
    elif len(clues) == 0:
       print("bagels")
    else:
       print(clues)
if guess != secret_num:
    print("You lost! The secret number was:", secret_num)
