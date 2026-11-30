secret_num = "427"
guess = "417"


for i in range(len(secret_num)):
  if guess[i] == secret_num[i]:
    print("fermi")
  elif guess[i] in secret_num:
    print("pico") 
  elif guess[i] not in secret_num:
    print("bagels")
