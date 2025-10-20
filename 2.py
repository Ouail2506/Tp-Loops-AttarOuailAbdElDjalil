secretNumber = 10
x= int( input(" Guess the secret number : "))
while x != secretNumber:
    if x > secretNumber:
        print("Too high! Try again.")
    else: 
        print("Too low! Try again.")
    x= int( input(" Guess the secret number : "))
print (" Congratulations! You've guessed it.")


# secretNumber = 10
# x= int( input(" Guess the secret number : "))

# while x != secretNumber:
#     if  x > secretNumber + 5 :
#         print("Too high! Try again.")

#     elif x > secretNumber :
#         print("High! Try again.")

#     elif x < secretNumber - 5:
#         print("Too low! Try again.")

#     else: 
#         print("Low! Try again.")
#     x= int( input(" Guess the secret number : "))

# print (" Congratulations! You've guessed it.")