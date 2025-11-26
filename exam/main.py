print('no1')
class Book:
    def init(self,fulname,name,cost):
        self.muallif=fulname
        self.nom=name
        self.narx=cost
Book1=Book("Lev Tolstoy","urush va tinchlik","500.000")
print(Book1.muallif)
print(Book1.nom)
print(Book1.narx)

print('no2')
class Person:
    def init(self,name,age):
        self.ism=name
        self.yosh=age
person1=Person("otabek","13")
print(person1.ism)
print(person1.yosh)

print('no3')

print('no4')
class About_myself:
    def init(self,name,age,subject,color):
        self.ism=name
        self.yosh=age
        self.fan=subject
        self.rang=color
myself=About_myself("otabek","13","IT","oqqora")
print(myself.ism)
print(myself.yosh)
print(myself.fan)
print(myself.rang)