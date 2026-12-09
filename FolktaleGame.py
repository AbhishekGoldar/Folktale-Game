room = "starting"
coins = 0
solved = []
game_running = True

while game_running:
    if room == "starting":
        print("You woke up in a cave. In the cave, there is a door and a big chest.")
        print("Enter 1 to go through the door.")
        print("Enter 2 to try to unlock the chest.")

        answer = input("1-2: ")

        if answer == "1":
            room = "door"
        elif answer == "2":
            room = "chest"
        else:
            print("Invalid input entered")

    elif room == "chest":
        if coins >= 3:
            print("You win!")
            game_running = False
        else:
            print("You need three coins to unlock the chest, but you only have " + str(coins) + "!")
            room = "starting"

    elif room == "door":
        print("You enter a massive room with five glowing paths.")
        print("Enter 1 for the math puzzle.")
        print("Enter 2 for the age puzzle.")
        print("Enter 3 for the riddle.")
        print("Enter 4 for the number puzzle.")
        print("Enter 5 for the word puzzle.")
        print("Enter 6 to go back to the starting room.")

        answer = input("1-6: ")

        if answer == "1":
            room = "math"
        elif answer == "2":
            room = "math2"
        elif answer == "3":
            room = "riddle"
        elif answer == "4":
            room = "numbers"
        elif answer == "5":
            room = "words"
        elif answer == "6":
            room = "starting"
        else:
            print("Invalid input entered")

    elif room == "math":
        if "math" in solved:
            print("You already solved this puzzle.")
            room = "door"
        else:
            print("What is the second derivative of sin(x) + 2x² + 5?")
            print("a: 8 + cos(x)")
            print("b: 4 - sin(x)")
            print("c: 4 + sin(x)")
            print("d: 4 - cos(x)")

            answer = input("a-d: ").lower()

            if answer == "b":
                print("That is correct! You have been awarded 1 coin.")
                coins += 1
                solved.append("math")
                room = "door"
            elif answer == "a" or answer == "c" or answer == "d":
                print("Sorry, that is incorrect.")
            else:
                print("Invalid input entered")

    elif room == "math2":
        if "math2" in solved:
            print("You already solved this puzzle.")
            room = "door"
        else:
            print("A father and his son have a combined age of 64 years.")
            print("Eight years ago, the father's age was five times the son's age.")
            print("Find the present ages of both.")
            print("a: Father: 45 years, Son: 15 years")
            print("b: Father: 50 years, Son: 18 years")
            print("c: Father: 48 years, Son: 16 years")
            print("d: Father: 52 years, Son: 19 years")

            answer = input("a-d: ").lower()

            if answer == "c":
                print("That is correct! You have been awarded 1 coin.")
                coins += 1
                solved.append("math2")
                room = "door"
            elif answer == "a" or answer == "b" or answer == "d":
                print("Sorry, that is incorrect.")
            else:
                print("Invalid input entered")

    elif room == "riddle":
        if "riddle" in solved:
            print("You already solved this puzzle.")
            room = "door"
        else:
            print("I speak without a mouth and hear without ears. What am I?")
            print("a: A shadow")
            print("b: An echo")
            print("c: A dream")
            print("d: The wind")

            answer = input("a-d: ").lower()

            if answer == "b":
                print("That is correct! You have been awarded 1 coin.")
                coins += 1
                solved.append("riddle")
                room = "door"
            elif answer == "a" or answer == "c" or answer == "d":
                print("Sorry, that is incorrect.")
            else:
                print("Invalid input entered")

    elif room == "numbers":
        if "numbers" in solved:
            print("You already solved this puzzle.")
            room = "door"
        else:
            print("What is the next number in the sequence: 2, 4, 8, 16, ...?")
            print("a: 20")
            print("b: 24")
            print("c: 32")
            print("d: 64")

            answer = input("a-d: ").lower()

            if answer == "c":
                print("That is correct! You have been awarded 1 coin.")
                coins += 1
                solved.append("numbers")
                room = "door"
            elif answer == "a" or answer == "b" or answer == "d":
                print("Sorry, that is incorrect.")
            else:
                print("Invalid input entered")

    elif room == "words":
        if "words" in solved:
            print("You already solved this puzzle.")
            room = "door"
        else:
            print("Rearrange the letters 'LISTEN' to make another word.")
            print("a: SILENT")
            print("b: TINSEL")
            print("c: STOLEN")
            print("d: TINSELS")

            answer = input("a-d: ").lower()

            if answer == "a":
                print("That is correct! You have been awarded 1 coin.")
                coins += 1
                solved.append("words")
                room = "door"
            elif answer == "b" or answer == "c" or answer == "d":
                print("Sorry, that is incorrect.")
            else:
                print("Invalid input entered")

    print("")