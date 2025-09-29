#Codewars "Capitals first!" solution
#Splits string into a list, determines if they are alphabetical, then sorts by case for the first character.
#Joins sorted lists with uppercase being first, and returns the new string.
# https://www.codewars.com/kata/55c353487fe3cc80660001d4/solutions/python 

def capitals_first(text):
    textList = text.split()
    upperWords = []
    lowerWords = []
    for word in textList:
        if word[0].isalpha() == False:
            pass
        elif word[0].isupper() == True:
            upperWords.append(word)
        else:
            lowerWords.append(word)
    sortedWords = upperWords + lowerWords
    return(" ".join(sortedWords))
    pass 