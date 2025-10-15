import pandas


df = pandas.read_csv("hotels.csv", dtype={"id":str})
df_cards = pandas.read_csv("cards.csv", dtype=str)
df_cards = df_cards.to_dict(orient="records")
df_cards_security = pandas.read_csv("card_security.csv", dtype=str)

class Hotel:
    def __init__(self, hotel_id):
        self.hotel_id = hotel_id
        self.name = df.loc[df["id"] == hotel_id, "name"].squeeze()
        self.city = df.loc[df["id"] == hotel_id, "city"].squeeze()

    def book(self):
        """Books a hotel by changing its availability to no"""
        df.loc[df["id"] == self.hotel_id, "available"] = "no"
        df.to_csv("hotels.csv", index=False)

    def available(self):
        """Checks if the hotel is available"""
        availability = df.loc[df["id"] == self.hotel_id, "available"].squeeze()
        if availability == "yes":
            return True
        else:
            return False

class CreditCard:
        def __init__(self, number):
            self.number = number


        def validate(self, exp, holder, cvc):
            card_data = {"number": self.number, "expiration": exp,
                         "cvc": cvc, "holder": holder}
            if card_data in df_cards:
                return True
            else:
                return False


class SecureCreditCard(CreditCard):
    def authenticate(self, given_password):
        password = df_cards_security.loc[df_cards_security["number"] == self.number, ["password"]].squeeze()
        if password == given_password:
            return True
        else:
            return False


class ReservationTicket:
    def __init__(self, customer_name, hotel_object):
        self.customer_name = customer_name
        self.hotel = hotel_object


    def generate(self):
        content = f"""Thank you for your reservation, 
        Here are your booking data:
        Name: {self.customer_name}
        Hotel name: {self.hotel.name}
        Hotel City: {self.hotel.city}
        """
        return content

class SpaTicket:
    def __init__(self, name, hotel_object):
        self.name = name
        self.hotel = hotel_object

    def generate(self):
        content = f"""Thank you for your SPA reservation.
        Here are your SPA booking data:
        Name: {self.name}
        Hotel name: {self.hotel.name}

        """
        return content


print(df)
hotel_ID = input("Enter an id for the hotel: ")
hotel = Hotel(hotel_ID)

if hotel.available():
    credit_card = SecureCreditCard("1234567890123456")
    if credit_card.validate("12/26", "JOHN SMITH", "123"):
        if credit_card.authenticate(given_password="mypass"):
            print("Your card is confirmed")
            hotel.book()
            name = input("Enter your name: ")
            offer = input("Do you want a spa package?")
            if offer == "yes":
                spa_ticket = SpaTicket(name, hotel)
                print(spa_ticket.generate())
            else:
                reservation_ticket = ReservationTicket(name, hotel)
                print(reservation_ticket.generate())
        else:
            print("Your password is wrong!")
    else:
        print("There is a problem with your payment, try to check the data")
else:
    print("Hotel is not free")