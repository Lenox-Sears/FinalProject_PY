class Customer:
    next_customer_id = 1
    def __init__(self, last_name, phone_number):
        self.strLastName = last_name
        self.intCustomerID = Customer.next_customer_id
        self.strPhoneNumber = phone_number
        Customer.next_customer_id += 1
    def display(self):
        print("-Customer Information")
        print(f"Customer ID: {self.intCustomerID}")
        print(f"Last Name: {self.strLastName}")
        print(f"Phone Number: {self.strPhoneNumber}")
class Rental:
    next_rental_id = 1
    def __init__(self, customer_id, skis, snowboards, hours):
        self.intRentalID = Rental.next_rental_id
        self.intCustomerID = customer_id
        self.intSkisRented = skis
        self.intSnowboardsRented = snowboards
        self.intRentalLength = hours
        self.isClosed = False
        Rental.next_rental_id += 1
    def display(self):
        print("-Rental informations-")
        print(f"Rental ID: {self.intRentalID}")
        print(f"Customer ID: {self.intCustomerID}")
        print(f"Skis Rented: {self.intSkisRented}")
        print(f"Snowboards Rented: {self.intSnowboardsRented}")
        print(f"Rental Length: {self.intRentalLength} hours")
        if self.isClosed:
            print("Status: Closed")
        else:
            print("Status: Open")
class Shop:
    def __init__(self, skis, snowboards):
        self.SKInventory = 0
        self.SBInventory = 0
        self.cust_list = []
        self.rent_list = []
        self.total_income = 0
        self.setup_inventory(skis, snowboards)
    def setup_inventory(self, NumSK, NumSB):
        self.intSkisInventory = NumSK
        self.intSnowboardsInventory = NumSB
    def find_customer(self, intCustomerIDtoFind):
        for customer in self.cust_list:
            if customer.intCustomerID == intCustomerIDtoFind:
                return customer
        return None
    def find_rental(self, intRentalID):
        for rental in self.rent_list:
            if rental.intRentalID == intRentalID:
                return rental
        return None
    def find_rentals_for_customer(self, intCustomerID):
        customer_rentals = []
        for rental in self.rent_list:
            if rental.intCustomerID == intCustomerID:
                customer_rentals.append(rental)
        return customer_rentals
    def add_customer(self, last_name, phone_number):
        customer = Customer(last_name, phone_number)
        self.cust_list.append(customer)
        print("Customer successfully added")
        print(f"Your Customer ID is: {customer.intCustomerID}")
        return customer
    def new_rental(self, customer_id, skis, snowboards, hours):
        customer = self.find_customer(customer_id)
        if customer is None:
            print("Customer ID not found.")
            return None
        if skis < 0 or snowboards < 0 or hours <= 0:
            print("Invalid rental information.")
            return None
        if skis == 0 and snowboards == 0:
            print("You must rent at least one piece of equipment.")
            return None
        if skis > self.intSkisInventory:
            print("Not enough skis available.")
            return None
        if snowboards > self.intSnowboardsInventory:
            print("Not enough snowboards available.")
            return None
        rental = Rental(customer_id, skis, snowboards, hours)
        self.rent_list.append(rental)
        self.intSkisInventory -= skis
        self.intSnowboardsInventory -= snowboards
        print("\nRental successfully created!")
        print("Your Rental ID is:", rental.intRentalID)
        return rental
    def complete_rental(self, intRentalID):
        rental = self.find_rental(intRentalID)
        if rental is None:
            print("Rental ID not found.")
            return
        if rental.isClosed:
            print("This rental has already been completed.")
            return
        ski_charge = rental.intSkisRented * 15 * rental.intRentalLength
        snowboard_charge = rental.intSnowboardsRented * 10 * rental.intRentalLength
        total_charge = ski_charge + snowboard_charge
        rental.isClosed = True
        self.intSkisInventory += rental.intSkisRented
        self.intSnowboardsInventory += rental.intSnowboardsRented
        self.total_income += total_charge
        print("Rental successfully returned!")
        print(f"Total Charge: ${format(total_charge)}")
    def display_inventory(self):
        print("-Iventory-")
        print(f"Skis Available: {self.intSkisInventory}")
        print(f"Snowboards Available: {self.intSnowboardsInventory}")
    def display_open_rentals(self):
        print("-Open Rentals-")
        found = False
        for rental in self.rent_list:
            if not rental.isClosed:
                rental.display()
                found = True
        if not found:
            print("There are currently no open rentals.")
    def display_statistics(self):
        print("-Shop Statistics-")
        print(f"Total Income: ${format(self.total_income)}")
        print(f"Total Customers: {len(self.cust_list)}")
        print(f"Total Rentals: {len(self.rent_list)}")
        open_rentals = 0
        for rental in self.rent_list:
            if not rental.isClosed:
                open_rentals += 1
        print(f"Open Rentals: {open_rentals}")