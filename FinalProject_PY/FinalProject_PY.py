class Customer:
    def __init__(self, lname, IDnum, Pnum):
        self.lname = lname
        self.IDnum = IDnum
        self.Pnum = Pnum
    def display(self):
        print("-Renter Details-")
        print(f"Renter Last Name: {self.lname}")
        print(f"Renter ID Number: {self.IDnum}")
        print(f"Renter Phone Number: {self.Pnum}")
Renter1 = Customer("Briggens", 432, "526-982-0192")
Renter1.display()

class Rental:
    def __init__(self, RentIDnum, CustIDnum, SKRented, SBRented, RentTime):
        self.RentIDnum = RentIDnum
        self.CustIDnum = CustIDnum
        self.SKRented = SKRented
        self.SBRented = SBRented
        self.RentTime = RentTime
    def display(self):
        print()
        print("-Rental Details-")
        print(f"Rental ID Number: {self.RentIDnum}")
        print(f"Customer ID Number: {self.CustIDnum}")
        print(f"Skis Rented: {self.SKRented}")
        print(f"Snowboards Rented: {self.SBRented}")
        print(f"Rental Time (Hours): {self.RentTime}")
Rental1 = Rental("124-26-92", 92, 4, 6, 8)
Rental1.display()


