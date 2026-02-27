import datetime
import calendar
from expense import Expense
import csv
import sys

def main(arg1=None):
    if arg1=="clear_csv":
        with open("expenses.csv","w") as file:
            file.write("")
        print("CSV file cleared.")
        return
    
    file_path= "expenses.csv"
    budget = 2000.0
    print("Welcome to the expense tracker!")
    expense_object = get_user_expense()
    save_expense_tofile(expense_object,file_path)
    summarize_expense(file_path, budget)

def find_remaining_days_ofmonth(): # to find the ramaining days of the month from current date
    today = datetime.date.today()
    _, num_days_in_month = calendar.monthrange(today.year, today.month)
    remaining_days = num_days_in_month - today.day
    return remaining_days

def get_user_expense():

    expense_name = input("Enter expense name: ")

    while True:
        expense_amount = input("Enter expense amount: ")
        if expense_amount.isdigit():
            expense_amount = float(expense_amount)
            break
        else:
            print("Invalid amount. Please enter a numeric value.")
            
    
    categories =[
        "Food",
        "Home",
        "Work",
        "Fun",
        "Misc"
        ]
    while True: 
        print("Enter a category number: ")
        for i,cat in enumerate(categories,start=1):
            print(f"{i}. {cat}")
        
        selected_category = input("Select a category number: ")
        if int(selected_category) in range(1,len(categories)+1):
            new_expense = Expense(name=expense_name,amount=expense_amount,category=categories[int(selected_category)-1])
            #print("Expense input recieved.")
            return new_expense
        else:
            print("Invalid category. Please try again.")


def save_expense_tofile(expense_to_enter, file_path):
    with open(file_path,"a") as file:
        file.write(f"{expense_to_enter.name},{expense_to_enter.amount},{expense_to_enter.category}\n")
    #print("Expense saved.")

def summarize_expense(file_path,budget):
    print("Summary of expenses")
    expenses = []
    total_amount= 0.0
    with open(file_path,"r") as file:
        reader = csv.DictReader(file,fieldnames=["name", "amount", "category"])
        for row in reader:
            expense = Expense(
                name=row["name"],
                amount=float(row["amount"]),
                category=row["category"]
            )
            total_amount += float(row["amount"])
            expenses.append(expense)
    
    print(f"You have total {len(expenses)} expenses totalling {total_amount}")

    category_summary = {}
    print("Expenses by category:")
    for row in expenses:
        if row.category in category_summary:
            category_summary[row.category] += row.amount
        else:
            category_summary[row.category] = row.amount
    
    for category, amount in category_summary.items():
        print(f"{category}: {amount}")
        
    remaining_budget = budget - total_amount

    if remaining_budget <=0:
       remaining_budget=0
       budget_per_day=0
    else:
        remaining_days = find_remaining_days_ofmonth()
        budget_per_day = remaining_budget / remaining_days


    print("Budget")
    print(f"You have {remaining_budget} remaining budget for the month. That is {budget_per_day/30} per day")
        

if __name__ == "__main__":
    
    main(sys.argv[1] if len(sys.argv) > 1 else None)