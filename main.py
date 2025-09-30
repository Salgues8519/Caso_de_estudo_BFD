from datetime import datetime
from abc import ABC, abstractmethod



book_ = []
member_ = {}
loan_ = []

def save_book_(book_data):
    book_.append(book_data)

def search_book_id():
    research_id = int(input("Insert ID: "))
    return Book.searchBook(research_id)

def save_member_(member_data):
    member_id = member_data["idMember"]
    member_[member_id] = member_data

def search_member_id():
    research_id = int(input("Insert ID: "))
    return Member.searchMember(research_id)

def save_loan_(loam_data):
    loan_.append(loam_data)


class Book:
    def __init__(self, idBook, title, author, genre, publish_date, available):
        self.idBook = idBook
        self.title = title
        self.author = author
        self.genre = genre
        self.publish_date = publish_date
        self.available = available
    
    def to_dict(self):
        return {
            "idBook": self.idBook,
            "title": self.title,
            "author": self.author,
            "genre": self.genre,
            "publish_date": self.publish_date,
            "available": self.available
            }
    
    @classmethod
    def registerBook(cls):
    
        ini_id = 0
        for item in book_:
            current_id = item["idBook"]
            if current_id > ini_id:
                ini_id = current_id
        new_id = ini_id + 1
        title = input("Insert title: ")
        author = input("Insert Author: ")
        genre = input("Insert genre: ")
        publish_date = input("Insert publish date (AAAA-MM-DD): ")

        print(f"Book '{title}'(ID: {new_id}) registered.")

        new_book = cls(
            idBook=new_id, 
            title=title, 
            author=author, 
            genre=genre, 
            publish_date=publish_date,
            available = True
            )
        save_book_(new_book.to_dict())
    
    @classmethod
    def searchBook(cls, search_id_book):
        for item in book_:
            id_item = item['idBook']
            if id_item == search_id_book:
                return f'Book found: {item}'
        return 'Book not found' 
    
    @classmethod
    def disableBook(cls, research_id_book):
        for item in book_:
            current_id = item["idBook"]
            if current_id == research_id_book:
                item['available'] = False
                print("Book disable")
                return
        print('Book not found')


class Member:
    def __init__(self, idMember, name, email, CPF, password):
        self.idMember = idMember
        self.name = name
        self.email = email
        self.cpf = CPF
        self.password = password

    def to_dict(self):
        return{
            "idMember": self.idMember,
            "name": self.name,
            "email":self.email,
            "CPF": self.cpf,
            "password": self.password
        }

    @classmethod
    def registerMember(cls):
        member1 = Member( 1,  "Ana Silva", "ana.silva@email.com", "111.222.333-44","abc2222")
        member2 = Member( 2,  "Bruno Costa", "bruno.c@email.com", "555.666.777-88","def4444")
        member3 = Member( 3,  "Carla Souza", "carla.s@email.com", "999.888.777-66","ghi6666")
        member4 = Member( 4, "Diego Mendes", "diego.m@email.com", "444.333.222-11","jkl-8888")
        member5 = Member( 5, "Elisa Gomes", "elisa.g@email.com", "000.111.222-33","9mno0000")

        members_list = [member1, member2, member3, member4, member5]
        
        for member_i in members_list:
            member_data = member_i.to_dict()

            save_member_(member_data)
                
        print(f"\n Parabéns.{len(members_list)} contas foram cadastradas com sucesso!")

    @classmethod
    def searchMember(cls,search_member_id):
        for item in member_:
            id_item = item['idMember']
            if id_item == search_member_id:
                return f'Member found: {item}'
        return 'Member not found'

    @classmethod
    def list_members(cls):
        for member_data in member_.values():
            print(member_data)

    @classmethod
    def delete_member(cls, search_member_id):
        try:
            del member_[search_member_id]
            print(f'Member ID: {search_member_id} deleted successfully')
        except KeyError:
            print(f'Member ID: {search_member_id} not found')


class Loan:
    def __init__(self,idLoam, idBook, idMember, request_data, return_data):
        self.idLoam = idLoam
        self.idBook = idBook
        self.idMember = idMember
        self.request_data = request_data
        self.return_data = return_data

    def to_dict(self):
        return {
            "idLoam": self.idLoam,
            "idBook": self.idBook,
            "idMember": self.idMember,
            "request_data": self.request_data,
            "return_data": self.request_data
        }

    @classmethod
    def createLoan(cls):
        ini_id = 0
        for item in loan_:
            current_id = item["idLoam"]
            if current_id > ini_id:
                ini_id = current_id
        new_id = ini_id + 1
        try:        
            userId = int(input('Insert member ID: '))
            bookId = int(input('insert book ID: '))

            request_date = datetime.now().strftime("%Y-%m-%d")
            return_date = input('Enter return date: ')
        except:
            print("Erro")
            return
        
        member_result = Member.searchMember(userId)
        book_result = Book.searchBook(bookId)
        if member_result == 'Member not found' or member_result is None:
            print("ERRO: Membro não encontrado.")
            return
        if book_result == 'Book not found' or book_result is None:
            print("ERRO: Livro não encontrado.")
            return
        if book_result['available'] is not True:
            print(f"ERRO: Livro '{book_result['title']}' já está emprestado ou indisponível.")
            return
        
        Book.disableBook(bookId)
        
        new_loan = cls(
            idLoam=new_id,
            idBook=bookId,
            idMember=userId,
            dataPedido=request_date,
            data_para_devolucao=return_date
        )
        
        save_loan_(new_loan.to_dict())

    @classmethod
    def getDetails(cls):
        for loan_data in loan_:
            print(loan_data)

    @classmethod
    def cancel_loan(cls, idLoam):
        try:
            del loan_[idLoam]
            print(f'Loan: {idLoam} deleted sucessfully')
        except:
            print(f"Loan {idLoam} not found")



Member.registerMember()
Member.list_members()
Book.registerBook()
Book.registerBook()
Book.registerBook()
print(Book.searchBook(search_id_book= 1))
print(Book.disableBook(research_id_book=2))
print(Book.disableBook(research_id_book= 4))
print(Member.searchMember(search_member_id= 2))
print(Member.delete_member(search_member_id=2))
Loan.createLoan()
Loan.createLoan()
Loan.getDetails()
Loan.cancel_loan(idLoam= 2)
