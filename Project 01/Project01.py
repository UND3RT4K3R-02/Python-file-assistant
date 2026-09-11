from sys import argv
Script, user_name = argv
Blood = ">>> "

filename_01 = "test.txt"
filename_02 = "warmup.txt"
filename_03 = "ex15_sample.txt"

def Intro__init__():

    print(f"Hi {user_name}, I'm {Script} your Assistant.")
    print("Here are the features i have below:")

    print("NOTICE!!: INDICATE WITH NUMBERS")

    print("(1) Read/open files.\n(2) rewrite files.")
    
    print("What feature would you like to use? Sir")

    Y = int(input(Blood))

    if Y == 1:

        print("Here are the files available, sir")
        print("(1) test.txt \n(2) warmup.txt \n(3) ex15_sample.txt \n")
        print("Which file would you like to open?, sir")

        X = int(input(Blood))

        if X == 1:
            txt_01 = open(filename_01)
            print(txt_01.read())

        elif X == 2:
            txt_02 = open(filename_02)
            print(txt_02.read())

        elif X == 3:
            txt_03 = open(filename_03)
            print(txt_03.read())
        else:
            print("NO SUCH FILE")

    elif Y == 2:

        print("Which file would you like to rewrite sir?")
        print("(1) test.txt \n(2) warmup.txt \n(3) ex15_sample.txt \n")
    
        V = int(input(Blood))

        if V == 1:

            print(f"I'm going to rewrite {filename_01}")
            print("hit ENTER to continue")
            N = input(Blood)
            
            print("Opening the file...")
            target = open(filename_01, "w")

            print("Erazing the file... Bye!")
            target.truncate()

            print("Now I'm going to need a few lines to rewrite the file sir")
            line_1 = input("line_1 ")
            line_2 = input("line_2 ")
            line_3 = input("line_3 ")

            print("I'm going to write these to the file sir")
            target.write(f"{line_1} \n{line_2} \n{line_3}")

            print("Alright, all done sir")
            print("Now open the file and check it out")
            target.close()

        elif V == 2:

            print(f"I'm going to rewrite {filename_02}")
            print("hit ENTER to continue")
            input(Blood)

            print("Opening the file...")
            target = open(filename_02, "w")

            print("Erazing the file... Bye!")
            target.truncate()

            print("Now I'm going to need a few lines to rewrite the file sir")
            line_1 = input("line_1 ")
            line_2 = input("line_2 ")
            line_3 = input("line_3 ")

            print("I'm going to write these to the file sir")
            target.write(f"{line_1} \n{line_2} \n{line_3}")

            print("Alright, all done sir")
            print("Now open the file and check it out")
            target.close()

        elif V == 3:

            print(f"I'm going to rewrite {filename_03}")
            print("hit ENTER to continue")
            input(Blood)

            print("Opening the file...")
            target = open(filename_03, "w")

            print("Erazing the file... Bye!")
            target.truncate()

            print("Now I'm going to need a few lines to rewrite the file sir")
            line_1 = input("line_1 ")
            line_2 = input("line_2 ")
            line_3 = input("line_3 ")

            print("I'm going to write these to the file sir")
            target.write(f"{line_1} \n{line_2} \n{line_3}")

            print("Alright, all done sir")
            print("Now open the file and check it out")
            target.close()
        else:
            print("NO SUCH FILE TO REWRITE")
    else:
        print("COMMAND ERROR")
       
Intro__init__()
