ballPosition = 1;
print(" |*|,|_|,|_|")
print("There are three cups in front of you. The ball is under the first cup. You will be given a mix of the cups, and you have to guess where the ball is.")

shuffle = "AAABBBCCC"
print("Enter the sequence of the shuffle (e.g. ABACBC): ")
shuffle = input()

for char in shuffle:
    if char == 'A' and ballPosition == 1:
        ballPosition = 2
    elif char == 'A' and ballPosition == 2:
        ballPosition = 1
    elif char == 'A' and ballPosition == 3:
        ballPosition = 3
    elif char == 'B' and ballPosition == 1:
        ballPosition = 1
    elif char == 'B' and ballPosition == 2:
        ballPosition = 3
    elif char == 'B' and ballPosition == 3:
        ballPosition = 2
    elif char == 'C' and ballPosition == 1:
        ballPosition = 3
    elif char == 'C' and ballPosition == 2:
        ballPosition = 2
    elif char == 'C' and ballPosition == 3:
        ballPosition = 1
    
print("Where is the ball? Enter 1, 2, or 3: ")
guess = int(input())
if guess == ballPosition:
    print("Congratulations! You guessed correctly.")
else:
    print("Sorry, that's not the right position. The ball was under cup number", ballPosition)

if ballPosition == 1:
    print(" |*|,|_|,|_|")
elif ballPosition == 2:
    print(" |_|,|*|,|_|")
elif ballPosition == 3:
    print(" |_|,|_|,|*|")