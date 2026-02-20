class Flashcard:
    def __init__(self, word, meaning):
        self.word=word
        self.meaning=meaning

    def __str__(self):
        return self.word+'('+self.meaning+')'

flash=[]
print("Welcome to Flashcard Application")

while True:
    word=input("Enter The word you want to add to flashcard:")
    meaning=input("Enter the meaning of the word:")
    flash.append(Flashcard(word,meaning))

    option=int(input("Enter 0 if you want to add another Flashcard otherwise enter 1:"))
    if option == 1:
        break


print("Your Flashcards:")
for i in flash:
    print(".",i)