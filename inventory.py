
#========The beginning of the class==========
class Shoe:

    def __init__(self, country, code, product, cost, quantity):
        '''
        Initialise the attributes
        '''

        self.country = country
        self.code = code
        self.product = product
        self.cost = cost
        self.quantity = quantity


    def get_cost(self):     
        '''
        Add the code to return the cost of the shoe in this method.
        '''
        return self.cost
    

    def get_quantity(self):
        '''
        Add the code to return the quantity of the shoes.
        '''
        return self.quantity
    
    def __str__(self):
        '''
        Add a code to returns a string representation of a class.
        '''
        return (f"Country: {self.country}\n"
               f"Code: {self.code}\n"
               f"Product: {self.product}\n"
               f"Cost: {self.cost}\n"
               f"Quantity: {self.quantity}\n"
               "___________________________________________"
        )


#=============Shoe list===========
'''
The list will be used to store a list of objects of shoes.
'''
shoe_list = []



#==========Functions outside the class==============
def read_shoes_data():
    '''
    This function will open the file inventory.txt
    and read the data from this file, then create a shoes object with this data
    and append this object into the shoes list. 
    '''
try:
    with open("inventory.txt", "r") as file:
        next(file)

        for lines in file: 
            
            total_stock = lines.strip()
            stock = total_stock.split(",")

            shoe_list.append(Shoe(stock[0], stock[1], stock[2], float(stock[3]), int(stock[4])))

except FileNotFoundError:
    print("The file does not exist.")


def capture_shoes():
    '''
    Allow user to create a shoe object
    and append this object inside the shoe list.
    '''
    print("Capture new shoe: ")
    new_shoe = Shoe(input("Enter the country: "), input("Enter the code: "), input("Enter the product: "), input("Enter the cost: "), input("Enter the quantity: "))
    shoe_list.append(new_shoe)


def view_all():
    '''
    Print the details of the shoes returned from the __str__ function. 
    '''
    if not shoe_list:
        print("No shoes in inventory")

    for shoe in shoe_list:
        print(shoe)
        print()

def re_stock():
    '''
    Find the shoe object with the lowest quantity,
    Ask the user if they want to add this quantity of shoes and then update it.
    '''
    if not shoe_list:
        print("No restock needed.")


    low_stock = min(shoe_list, key=lambda shoe: shoe.get_quantity())
    print(f"The shoe running low is {low_stock.product} with a quantity of: {low_stock.quantity}")

    while True:
        stockup = input("Do you want to restock this shoe? (yes/no): ").lower()

        if stockup == "yes":
            try: 
                new_quantity = int(input("Enter the amount of new stock?: "))
                low_stock.quantity += new_quantity
                print(f"Restocked!. New quantity for {low_stock.product} is: {low_stock.quantity}")

                break
            except ValueError:
                print("Please enter a valid number.")

        else:
            print("No changes made.")


def search_shoe():
    '''
     This function will search for a shoe from the list
     using the shoe code and return this object so that it will be printed.
    '''
    code = input("Enter shoe code to search: ").strip()
    print("___________________________________________")
    for shoe in shoe_list:
        if shoe.code.lower() == code.lower():
            print(shoe)
            return shoe
        
    print("Shoe not found.")
    return None


def value_per_item():
    '''
    Calculate the total value for each item.
    '''
    for shoe in shoe_list:
        value = float(shoe.get_cost()) * int(shoe.get_quantity())
        print(f"The total value for {shoe.product} is: {value}")

def highest_qty():
    '''
    Determine the product with the highest quantity and print this shoe as being for sale.
    '''
    if not shoe_list:
        print("No shoes in inventory.")

    high_stock = max(shoe_list, key=lambda shoe: shoe.get_quantity())

    print(f"\n ---FOR SALE---")
    print(f"The shoe with the highest stock is {high_stock.product}, with {high_stock.quantity} pairs")



#==========Main Menu=============
'''
A menu to execute the functions above.
'''

def menu():

    while True:
        print("\n-------Shoe Inventory Management System-------")
        print("1. View All Shoes"
              "\n2. Capture a new shoe"
              "\n3. Restock"
              "\n4. Search by code"
              "\n5. Value of item"
              "\n6. Highest stock"
              "\n7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_all()
        elif choice == "2":
            capture_shoes()
        elif choice == "3":
            re_stock()
        elif choice == "4":
            search_shoe()
        elif choice == "5":
            value_per_item()
        elif choice == "6":
            highest_qty()
        elif choice =="7":
            print("Closing management")
            break
        else:
            print("Invalid option, please enter a number between 1 to 7")


menu()