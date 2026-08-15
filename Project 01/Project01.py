from sys import argv
Script, user_name = argv
Blood = ">>> "

filename_01 = "test.txt"
filename_02 = "warmup.txt"
filename_03 = "ex15_sample.txt"

def Intro():

    print(f"Hi {user_name}, I'm {Script} your Assistant.")
    print("Here are the features i have below:")

    print("(1) Read/open files.\n(2) rewrite files.")
    print("What feature would you like to use? Sir")

    Y = input(Blood)

    if Y == "Read/open files.":

        print("Here are the files available, sir")
        print("test.txt \nwarmup.txt \nex15_sample.txt \n")
        print("Which file would you like to open?, sir")

        X = input(Blood)

        if X == 'test.txt':
            txt_01 = open(filename_01)
            print(txt_01.read())

        elif X == 'warmup.txt':
            txt_02 = open(filename_02)
            print(txt_02.read())

        elif X == 'ex15_sample.txt':
            txt_03 = open(filename_03)
            print(txt_03.read())
        else:
            print("NO SUCH FILE")

    elif Y == "rewrite files.":

        print("Which file would you like to rewrite sir?")
        print("test.txt \nwarmup.txt \nex15_sample.txt \n")
    
        V = input(Blood)

        if V == "test.txt":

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

        elif V == "warmup.txt":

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

        elif V == "ex15_sample.txt":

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
       
Intro()
