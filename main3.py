import pandas as pd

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


class ReservationTicket():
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





hotel1 = Hotel("188")
hotel2 = Hotel("188")

print(hotel1 == hotel2)




