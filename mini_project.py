from abc import ABC,abstractmethod
class multiplexTheater(ABC):#parentclass
    def __init__(self,name,slot,price):
        self.name=name
        self.slot=slot
        self.price=price
    @abstractmethod
    def display(self):
            pass
class nightShow(multiplexTheater):#first child class
    def __init__(self,name,slot,price):
        super().__init__(name,slot,price)
    def display(self):
        print( f"Movie Name:{self.name} Slot:{self.slot} Ticket Price:{self.price}")
class noonShow(multiplexTheater):#second child class
    def __init__(self,name,slot,price):
        super().__init__(name,slot,price)
    def display(self):
        print(f"Movie Name:{self.name} Slot:{self.slot} Ticket Price:{self.price}")
class theater:
    multiplex_Theater=[]# shared variable of class
    def __init__(self,name):
        self.name=name
    def add_show(self,shows):
        theater.multiplex_Theater.append(shows)
    @classmethod
    def total(cls):
            return len(cls.multiplex_Theater)
    @staticmethod
    def welcomeMsg():
            return"Welcome To Multiplex Theater!"
print(theater.welcomeMsg())
mt=theater("MULTIPLEX THEATER")
n1=nightShow("Annabelle","9 to 12",750)
n2=nightShow("Conjuring 2","12 to 3",985)
m1=noonShow("Avatar","1.30 to 3.30",700)
m2=noonShow("Jumanji","10 to 12.30",750)
mt.add_show(n1)
mt.add_show(n2)
mt.add_show(m1)
mt.add_show(m2)
#displaying everything
for shows in mt.multiplex_Theater:
    shows.display()
print("Total shows in a day: ",theater.total())
    

    
