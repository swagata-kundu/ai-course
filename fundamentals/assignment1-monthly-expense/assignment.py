class Expenses:
    def __init__(self):
        self.expenses = []
        self.budget = 0

    def add_expense(self, date, category, amount, description):
        self.expenses.append({'amount': amount, 'description': description, 'date': date, 'category': category})

    def total_expenses(self):
        return sum(expense['amount'] for expense in self.expenses)

    def show_expenses(self):
        for expense in self.expenses:
            if not expense['amount'] or not expense['description'] or not expense['date'] or not expense['category']:
                print("Incomplete expense entry found. Please ensure all fields are filled.")
                continue
            print(f"Amount: {expense['amount']}, Description: {expense['description']} on {expense['date']}, Category: {expense['category']}")
   
    def set_budget(self, budget):
        self.budget = budget
        
    def reset_expenses(self):
        self.expenses = []
        print("All expenses have been reset.")
   
   
    def check_budget(self):
        if self.budget == 0:
            print("Budget is not set.")
        elif self.total_expenses() > self.budget:
            print(f"Warning: You have exceeded your budget by {self.total_expenses() - self.budget}.")
        else:
            print(f"You are within your budget. Remaining budget: {self.budget - self.total_expenses()}.")
            
    def save_expenses(self, filename):
        with open(filename, 'w') as file:
            for expense in self.expenses:
                file.write(f"{expense['date']},{expense['category']},{expense['amount']},{expense['description']}\n")       
    
    def load_expenses(self, filename):
        self.reset_expenses()  # Reset expenses before loading new ones
        try:
            with open(filename, 'r') as file:
                for line in file:
                    date, category, amount, description = line.strip().split(',')
                    self.add_expense(date, category, float(amount), description)
        except FileNotFoundError:
            print(f"File {filename} not found. No expenses loaded.")
        except Exception as e:
            print(f"An error occurred while loading expenses: {e}") 


def main():
    
    _expenses = Expenses()
    filename = "expenses.csv"
    print("Welcome to the Expense Tracker!")
    while True:
        print("\nMenu:")
        print("1. Add Expense")
        print("2. view Expenses")
        print("3. Track Budget")
        print("4. Save Expenses")
        print("5. Load Expenses")
        print("6. Exit")
        
        user_input = int(input("Enter your choice (1-5): "))
        
        if user_input == 1:
            date = input("Enter the date (YYYY-MM-DD): ")
            category = input("Enter the category: ")
            amount = float(input("Enter the amount: "))
            description = input("Enter a description: ")
            _expenses.add_expense(date, category, amount, description)
            print("Expense added successfully.")
        elif user_input == 2:
            print("\nYour Expenses:")
            _expenses.show_expenses()
        elif user_input == 3:
            budget = input("Enter your budget: ")
            if budget.isdigit():
                _expenses.set_budget(float(budget))
                print(f"Budget set to {budget}.")
            else:
                print("Invalid budget input. Please enter a numeric value.")
            _expenses.check_budget()
        elif user_input == 4:
            _expenses.save_expenses(filename)
            print(f"Expenses saved to {filename}.")
        elif user_input == 5:
            _expenses.load_expenses(filename)
            print(f"Expenses loaded from {filename}.")
        elif user_input == 6:
            print("Exiting the Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a valid option (1-5).")   

if __name__ == "__main__":
    main()
    
    
