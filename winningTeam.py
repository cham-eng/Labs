teamApple = 0
teamBanana = 0
print("Enter the score for Team Apple: ")
teamApple = int(input())
print("Enter the score for Team Banana: ")
teamBanana = int(input())

if teamApple > teamBanana:
    print("Team Apple wins!")
elif teamBanana > teamApple:
    print("Team Banana wins!")
else:
    print("It's a tie!")