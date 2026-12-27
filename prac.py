
#integer checker

def integer_check(user_input):
    proceed = 1
    try:
        input_int = int(user_input)
        return input_int, proceed
    except ValueError:
        proceed = 0
        print("You entered a non integer. Type \"y\" to re-enter. ", end="")
        yes = input(" ")
        if yes.upper() != "Y":
            exit()
        else:
            return user_input, proceed

while True:
    proceed = 0
    while proceed == 0:
        print("Please enter first integer: ",end="")
        first = input("")
        first, proceed = integer_check(first)

    proceed = 0
    while proceed == 0:
        print("Please enter second integer: ", end="")
        second = input("")
        second, proceed = integer_check(second)
    #bigger checker
    if second >= first:
        first, second = second, first
    else:
        pass

    print("Choose from the following:"
          "\n1 - Minimum"
          "\n2 - Maximum")
    min_max = input("Input: ")

    if min_max == "1":
        print(second)
    elif min_max == "2":
        print(first)
    else:
        print(0)

    try_again = input("Do you want to try again? Type \'y\' to try again. ")
    if try_again.upper() != "Y":
        break