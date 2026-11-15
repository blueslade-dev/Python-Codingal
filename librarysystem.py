class Book:
    def __init__(self,title,author):
        self.title = title
        self.author = author
        self.is_Borrowed = False

    def borrow(self):
        if self.is_Borrowed == False:        
           self.is_Borrowed = True
           print("The book has been borrowed. Please kindly return it after one week.")
        elif self.is_Borrowed == True:
           print("You have already borrowed this book.Please return it after some time.")

    def return_book(self):
        if self.is_Borrowed == True:
            self.is_Borrowed = False
            self.msg = "Thanks for returning the book!"
            return self.msg            
            
        elif self.is_Borrowed == False:
            msg = "You haven't even borrowed the book!"
            return msg
        
Harry_Potter = Book("Harry Potter","J.K. Rowling")
Immune = Book("IMMUNE","Kurzgesagt")
Influence_the_masses = Book("Influence the Masses","Clever Fox")
books_available = {
Harry_Potter.title:Harry_Potter.author,
Immune.title:Immune.author,
Influence_the_masses.title:Influence_the_masses.author
}

def library_manager():
    print("Book available in Book title: Book Author Format:")
    print(books_available)
    book_input = input("Would you like to borrow a book? if Yes type 1 if No type anything else rather than 1").strip()
    if book_input == "1":
        choice = int(input("Which book do you want to borrow? Enter 1 for 'Harry Potter'\nEnter 2 for 'IMMUNE'\nEnter 3 for 'Influence the Masses'"))
        if choice == 1:
            Harry_Potter.borrow()
            
        elif choice == 2:
            Immune.borrow()
        elif choice == 3:
            Influence_the_masses.borrow()
        else:
            print("Invalid choice")
    else:
        print("Okay")
        return_choice = input("Do you want to return a book?(Yes/No)").capitalize()
        if return_choice == "Yes":
            book_to_return = input("Which book do you want to return?Enter 1 for 'Harry Potter'\nEnter 2 for 'IMMUNE'\nEnter 3 for 'Influence the Masses'")
            if book_to_return == 1:
                a=Harry_Potter.return_book()
                print(a)
                if Harry_Potter.msg == "Thanks for returning the book!":
                   print("Book returned")
                else:
                    print("You dont have the book")
                
            elif book_to_return == 2:
                b=Immune.return_book()
                print(b)
                if Immune.msg == "Thanks for returning the book!":
                    print("Book returned")
                else:
                    print("You dont have the book")
                
            elif book_to_return == 3:
                c=Influence_the_masses.return_book()
                print(c)
                if Immune.msg == "Thanks for returning the book!":
                    print("Book returned")
                else:
                    print("You dont have the book")
        

print(library_manager())
if library_manager() == None:
    print("The software is having problems.")        


    