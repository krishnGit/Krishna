import random
import string
import copy


collectionOfChar = string.ascii_letters + string.punctuation + string.digits + " "
listOfChar = list(collectionOfChar)

encryptedChar = copy.deepcopy(listOfChar)
random.shuffle(encryptedChar)

userInput = input("Enter your word to be Encrypted : ")
encryptedWord = ""

#--------------------------------------Encryption--------------------------------------

for char in userInput:
    indexPos = listOfChar.index(char)
    encryptedWord += encryptedChar[indexPos]
print(f"Your word is {userInput} and the Encrypted version of it is {encryptedWord}")
    
#----------------------------- Decryption--------------------------------------

userInput = input("Enter your word to be Decrypted : ")

decryptedWord = ""
for char in userInput:
    indexPos = encryptedChar.index(char)
    decryptedWord += collectionOfChar[indexPos]
print(f"Your word is {encryptedWord} and the Encrypted version of it is {decryptedWord}")

