import pandas as pd

from abc import ABC, abstractmethod

df = pd.read_csv("hotels.csv", dtype={"id":str})


class Hotel():
    watermark = "Real Estate Company" # class variable
    def __init__(self, id):
        self.id = id
        self.name = df.loc[df["id"] == id, "name"].squeeze()
        self.city = df.loc[df["id"] == id, "city"].squeeze()

    def book(self):
        df.loc[df["id"] == self.id, "available"] = "no"
        df.to_csv("hotels.csv", index=False)

    def available(self):
        availability = df.loc[df["id"] == self.id, "available"].squeeze()
        if availability == "yes":
            return True
        else:
            return False

    @classmethod
    def get_hotel_count(cls, data):
        return cls.watermark

    def __eq__(self, other):
        if self.id == other.id:
            return True
        else:
            return False

class Ticket(ABC):# To call this class I need to create a child class inheriting this class then overwrite "generate" method

    @abstractmethod
    def generate(self):
        pass

class ReservationTicket(Ticket):
    def __init__(self, user_name, hotel_instance):
        self.name = user_name
        self.hotel = hotel_instance

    def generate(self):
        content = f"""
        Thank you for your reservation.
        Here are your data:
        Name: {self.the_customer_name}
        Hotel name: {self.hotel.name}
        Hotel city: {self.hotel.city}
        """
        return content

    @property  # Looks like an instance method but behaves like a variable, so I can use it in other instance methods
    def the_customer_name(self):
        name = self.name.strip()
        name = name.title()
        return name

    @staticmethod # Don't get self or cls arguments, is like a function, doesn't have any reference to the class or instance
    def convert(amount):
        return amount * 1.2

class DigitalTicket(Ticket):
    def generate(self):
        return "Hello, this is a child inheriting an abstract class"




hotel1 = Hotel("188")
hotel2 = Hotel("134")

print(hotel1.name) # Instance - hotel1; variable - name = Instance variable
print(hotel2.name)

print(hotel1.available()) # Instance method
print(Hotel.get_hotel_count(data=df)) # class method called by class
print(hotel1.get_hotel_count(data=df)) # class method called by instance

print(hotel1.watermark) # Class variable, can be shared across all the instances
print(hotel2.watermark)
print(Hotel.watermark)

ticket = ReservationTicket("john smith ", hotel_instance=hotel1)
print(ticket.the_customer_name) # I don't need to call because this "the_customer_name" is a variable not a method
print(ticket.generate())

converted = ReservationTicket.convert(10) # Static method
print(converted)

print(hotel1 == hotel2) # Magic method, __eq__

digital_ticket = DigitalTicket()
digital_ticket.generate() # Calling the Abstract class and abstract method by inheriting in DigitalTicket class



