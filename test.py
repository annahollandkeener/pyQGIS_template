#File that tests user inputs to make sure they are valid
#Raising errors causes the program to stop and alert the user what needs to change

def isAWordOrAPhrase(thingToTest):
    if not isinstance(thingToTest, str):
        raise TypeError("\nThe input is NOT a word or phrase!\n")
    else:
        print("\nThe input IS a word or phrase!\n")
