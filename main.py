from expenses import add_expense, view_expenses, update_expense, delete_expense, search_expenses
from reports import total_expenses, monthly_report, category_report

def menu():
    while True:
        print('\n--- Personal Expense Tracker ---')
        print('1. Add expense\n2. View expenses\n3. Update expense\n4. Delete expense\n5. Search expenses\n6. Total expenses\n7. Monthly report\n8. Category report\n9. Exit')
        choice = input('Choose: ').strip()
        if choice == '1': add_expense()
        elif choice == '2': view_expenses()
        elif choice == '3': update_expense()
        elif choice == '4': delete_expense()
        elif choice == '5': search_expenses()
        elif choice == '6': total_expenses()
        elif choice == '7': monthly_report()
        elif choice == '8': category_report()
        elif choice == '9': break
        else: print('Invalid choice.')
if __name__ == '__main__': menu()
