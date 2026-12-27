#Program 6
#January 16, 2024
#Montanez, Andrei Chayne D.

#This program will ask the user to choose one of 3 numbers and depending on their choice, the output will differ.

#used functions for cleaner code and easier testing while programming
def right_arrow():
    #upper part
    for upper_asterisk in range(1,6):
        print('*'*upper_asterisk)
    #lower part
    for lower_asterisk in range(4,0,-1):
      print('*'*lower_asterisk)

def left_arrow():
    #upper part
    space_filler = 5
    for upper_asterisk in range(1,6):
        space = space_filler - upper_asterisk
        print(' '*space,'*'*upper_asterisk)
    #lower part
    for lower_asterisk in range(1,6):
        count = space_filler - lower_asterisk
        print(' '*lower_asterisk,'*'*count)

#alam ko na kaya siya sa list sir, pero naisip ko lang pano habang naglalaro ng lol :)
def double_arrow():
    #upper part
    for upper_asterisk in range(0, 6):
        char = [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ']
        location_right = -1 * (upper_asterisk)

        for left_upper in range(0, upper_asterisk):
            char[left_upper] = "*"
        for right_upper in range(location_right, 0):
            char[right_upper] = "*"

        print("".join(char))

    #lower part
    for lower_asterisk in range(4,0,-1):
        char = [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ']
        for left_lower in range(0,lower_asterisk):
            char[left_lower] = "*"
            location_right = -1 * lower_asterisk
        for right_lower in range(location_right,0):
            char[right_lower] = "*"

        print("".join(char))

#Allows user to pick another after displaying their first option
def allow_to_pick():
    print("Want to see the other numbers? To try again, type \"y\".",end = " ")
    yes_or_no = input(" ")
    if yes_or_no.upper() != "Y":
        print("The End. ")
        exit()


print("Hello!\n"
      "\n"
      "Please choose from the three\n"
      "1 - A Right Arrow \">\" made of asterisks\n"
      "2 - A Left Arrow \"<\" made of asterisks\n"
      "3 - A Double Arrow pointing at each other \"><\" made of asterisks\n"
      "4 - EXIT")

#while loop to allow user to re-enter input
while True:
    user = input("Input Here:  ")
    if user == "":
        yes_or_no = input("Enter something!. Type \"y\" to try again. ")
        if yes_or_no.upper() != "Y":
            break
    else:
        if user[-1] == "0" or user.isdecimal() == True :
              if user == "1":
                    right_arrow()
                    allow_to_pick()
              elif user == "2":
                    left_arrow()
                    allow_to_pick()
              elif user == "3":
                    double_arrow()
                    allow_to_pick()
              elif user == "4":
                    break
              else:
                    print("Only accepts 1, 2, or 3. Type \"y\" to try again. ", end=" ")
                    yes_or_no = input("")
                    if yes_or_no.upper() != "Y":
                          break
        else:
              print("Only accepts 1, 2, or 3. Type \"y\" to try again. ", end=" ")
              yes_or_no = input("")
              if yes_or_no.upper() != "Y":
                    break

print("The End. ")