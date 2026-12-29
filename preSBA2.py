
import sys

print("(1)happy (2)angry (3)sad (4)fear")
choice = input("Input the facial expression by enter the number:")

if choice not in ['1', '2', '3', '4']:
    print("Please input again")
    print("(1)happy (2)angry (3)sad (4)fear")
    choice = input("Input the facial expression by enter the number:")

if choice == "1":
    # Creating a 10x10 2D array with a happy face
    array = [[" " for _ in range(10)] for _ in range(10)]

    # Drawing a happy face on the array
    array[2][3:4] = "0"  # Eyes
    array[2][5:6] = "0"  # Eyes
    array[3][4:5] = "u"  # Mouth
    array[3][1] = '('     # Left cheek
    array[3][7] = ')'     # Right cheek
    # Printing the 2D array with the happy face
    for row in array:
        print(" ".join(row))
    print("This is the happy face.")


if choice == "2":
    # Creating a 10x10 2D array with a sad face
    array = [[" " for _ in range(10)] for _ in range(10)]

    # Eyes
    array[2][3] = array[2][5] = "0"
    array[3][3] = array[3][5] = "|"

    # Mouth
    array[4][4]="^"
    array[3][1] = '('     # Left cheeki
    array[3][7] = ')'     # Right cheek

    # Displaying the 2D array
    for row in array:
        print(" ".join(row))
    print("This is the sad face.")

if choice == "3":
    # Creating a 10x10 2D array with an angry face
    array = [[' ' for _ in range(10)] for _ in range(10)]

    # Drawing an angry face on the array
    array[3][2] = '#'
    array[2][3] = array[2][5] = "`"
    array[3][4]="^"
    array[3][1] = '('     # Left cheek
    array[3][7] = ')'     # Right cheek

    # Printing the 2D array with the angry face
    for row in array:
        print(' '.join(row))
    print("This is the angry face.")

if choice == "4":
    array = [[' ' for _ in range(10)] for _ in range(10)]

    #eye
    array[2][3] = ">"
    array[2][5] = "<"

    #mouth
    array[3][4]="-"


    array[3][1] = '['
    array[3][7] = ']'
    array[3][2] = '{'
    array[3][6] = '}'


    for row in array:
        print(' '.join(row))
    print("This is the fear face.")
