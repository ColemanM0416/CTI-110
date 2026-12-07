#Magan Coleman
#12/05
#P5LAB
#Self Ccheckout machine- using user defined functions
import random

def disperse_change(change):
    # Convert value to integer
    change = round(change * 100)
    print(f"Change owed as integer: ${change}")

    # Determine how many dollars and coins are needed
    num_dollars = change // 100
    change = change - (num_dollars*  100)

    num_quarters = change // 25
    change = change - (num_quarters * 25)

    num_dimes = change // 10
    change = change - (num_dimes * 10)

    num_nickles = change // 5
    change = change - (num_nickles * 5)

    num_pennies = change

    if num_dollars > 0:
        if num_dollars == 1:
            print(f"{num_dollars} Dollar")
        else:
            print(f"{num_dollars} Dollars")

    if num_quarters > 0:
        if num_quarters == 1:
            print(f"{num_quarters} Quarter")
        else:
            print(f"{num_quarters} Quarters")

    if num_dimes > 0:
        if num_dimes == 1:
            print(f"{num_dimes} Dime")
        else:
            print(f"{num_dimes} Dimes")

    if num_nickles > 0:
        if num_nickles == 1:
            print(f"{num_nickles} Nickle")
        else:
            print(f"{num_nickles} Nickles")

    if num_pennies > 0:
        if num_pennies == 1:
            print(f"{num_pennies} Penny")
        else:
            print(f"{num_pennies} Pennies")

    if change == 0:
        print("No change")

def main():
    #Logic goes here

    #Generate amount owed
    amount_owed = round(random.uniform(0.01, 100.00), 2)
    print(f"You owe: ${amount_owed:.2f}")

    #Create a variable for money put into machine
    cash_in = float(input("How much money will you put in the self-checkout? $"))

    #Calculate change owed to customer
    change = cash_in - amount_owed
    print(f"Change owed: ${change:.2f}")

    #Call the disperse_change function
    disperse_change(change)
    
#Call the main function
main()
