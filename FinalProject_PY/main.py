from classes import Shop

def add_customer(shop):
    last_name = input("Enter customer's last name: ")
    phone_number = input("Enter customer's phone number: ")
    shop.add_customer(last_name, phone_number)
def find_customer_menu(shop):
    customer_id = int(input("Enter Customer ID: "))
    customer = shop.find_customer(customer_id)
    if customer is None:
        print("Customer not found.")
    else:
        customer.display()
def display_customer_rentals(shop):
    customer_id = int(input("Enter Customer ID: "))
    customer = shop.find_customer(customer_id)
    if customer is None:
        print("Customer not found.")
        return
    rentals = shop.find_rentals_for_customer(customer_id)
    if len(rentals) == 0:
        print("This customer has no rentals.")
    else:
        for rental in rentals:
            rental.display()
def make_rental(shop):
    answer = input("Does the customer already have a Customer ID? (yes/no): ")
    if answer.lower() != "yes":
        print("Please use the Add a New Customer option first.")
        return
    customer_id = int(input("Enter Customer ID: "))
    customer = shop.find_customer(customer_id)
    if customer is None:
        print("Customer ID not found.")
        return
    skis = int(input("How many skis would you like to rent? "))
    snowboards = int(input("How many snowboards would you like to rent? "))
    hours = int(input("How many hours will you rent the equipment? "))
    shop.new_rental(customer_id, skis, snowboards, hours)
def return_rental(shop):
    rental_id = int(input("Enter Rental ID: "))
    shop.complete_rental(rental_id)
def display_customer(shop):
    find_customer_menu(shop)
def display_open_rentals(shop):
    shop.display_open_rentals()
def display_inventory(shop):
    shop.display_inventory()
def display_statistics(shop):
    shop.display_statistics()
def testing_demo():
    print("\n==========TEST==========")
    shop = Shop(20, 10)
    customer1 = shop.add_customer("Smith", "555-1111")
    customer2 = shop.add_customer("Jones", "555-2222")
    customer3 = shop.add_customer("Brown", "555-3333")
    customer1.display()
    customer2.display()
    customer3.display()
    rental1 = shop.new_rental(customer1.intCustomerID, 5, 2, 4)
    rental2 = shop.new_rental(customer2.intCustomerID, 3, 1, 2)
    rental3 = shop.new_rental(customer3.intCustomerID, 2, 3, 5)
    shop.display_open_rentals()
    shop.display_inventory()
    if rental1 is not None:
        shop.complete_rental(rental1.intRentalID)
    if rental2 is not None:
        shop.complete_rental(rental2.intRentalID)
    shop.display_open_rentals()
    if rental3 is not None:
        shop.complete_rental(rental3.intRentalID)
    shop.display_inventory()
    shop.display_statistics()
    print("\n==========END OF TEST==========")

def main():
    shop = Shop(50, 25)
    while True:
        print("\n========== SKI RENTAL SHOP ==========")
        print("1. Add a New Customer")
        print("2. Find and Display a Customer")
        print("3. Display All Rentals for a Customer")
        print("4. Display All Open Rentals")
        print("5. Make a New Rental")
        print("6. Return a Rental")
        print("7. Display Current Inventory")
        print("8. Display Aggregate Statistics")
        print("9. Run Testing Demo")
        print("0. Exit")
        choice = input("\nEnter your choice: ")
        if choice == "1":
            add_customer(shop)
        elif choice == "2":
            display_customer(shop)
        elif choice == "3":
            display_customer_rentals(shop)
        elif choice == "4":
            display_open_rentals(shop)
        elif choice == "5":
            make_rental(shop)
        elif choice == "6":
            return_rental(shop)
        elif choice == "7":
            display_inventory(shop)
        elif choice == "8":
            display_statistics(shop)
        elif choice == "9":
            testing_demo()
        elif choice == "0":
            print("Thank you for visiting the Ski Rental Shop!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()