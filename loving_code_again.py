import random
print("========================")
print("GUESSING GAMEEEEEE!!!!")
print("===========================")
tries = 5
answer = random.randint(1,10)
for attempts in range(tries):
    guess = int(input(("Pick a number between 1-10: ")))
    tries = tries-1
    if guess == answer:
        if tries == 5:
            print("Correct guess, on your first attempt! You're brilliant")
        else:
            print(f"Correct! After {attempts} attempts")
    else:
        if tries == 1:
            print(f"Wrong! You have {tries} try left".capitalize(), end="\n ----------------\n")
        elif tries == 0:
            print(f"Game over!")
            print("After 5 failed attempts, the answer is", answer)
        else:
            print(f"Wrong! You have {tries} tries left")