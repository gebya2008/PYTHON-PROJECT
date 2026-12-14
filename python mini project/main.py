#MAIN.PY
from datetime import datetime
from user import Customer, Admin

LOG_FILE = "placement.txt"


def log_action(user, action, details):
    time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"{time_now} | {user.name} ({user.role}) | {action} | {details}\n"
    with open(LOG_FILE, "a") as f:  # Append only, never overwrite
        f.write(entry)


def view_logs(user):
    if not user.can_view_all_logs():
        print("Access Denied: Only Admin can view full logs.")
        log_action(user, "VIEW_LOGS", "BLOCKED - Restricted action")
        return
    try:
        with open(LOG_FILE, "r") as f:
            print("\n--- BANK ACTIVITY LOG ---")
            print(f.read().strip() or "No logs yet.")
    except FileNotFoundError:
        print("No log file found yet.")


def filter_logs(user, query):
    if not user.can_view_all_logs():
        print("Access Denied: Only Admin can filter logs.")
        log_action(user, "FILTER_LOGS", "BLOCKED - Restricted action")
        return
    try:
        with open(LOG_FILE, "r") as f:
            matches = [line.strip() for line in f if query.lower() in line.lower()]
        print("\n--- FILTERED LOGS ---")
        print("\n".join(matches) if matches else "No matching records.")
    except FileNotFoundError:
        print("No log file found yet.")


def main():
    customer = Customer("Rahul", balance=5000)
    admin = Admin("BankManager")
    current_user = customer

    while True:
        print(f"\nCurrent User: {current_user.name} ({current_user.role})")
        print("1. Deposit  2. Withdraw  3. View Logs  4. Filter (User/Date)")
        print("5. Overwrite/Clear Logs  6. Switch User  7. Exit")
        choice = input("Choose (1-7): ").strip()

        if choice in ("1", "2"):
            if not isinstance(current_user, Customer):
                print("Blocked: Only Customers can perform transactions.")
                log_action(current_user, "TRANSACTION", "BLOCKED - Restricted to Customer")
                continue
            try:
                amt = float(input("Enter amount: "))
            except ValueError:
                print("Invalid number.")
                continue
            action = "DEPOSIT" if choice == "1" else "WITHDRAW"
            _, msg = current_user.deposit(amt) if choice == "1" else current_user.withdraw(amt)
            print(msg)
            log_action(current_user, action, msg)
        elif choice == "3":
            view_logs(current_user)
        elif choice == "4":
            query = input("Enter username or date (YYYY-MM-DD): ").strip()
            filter_logs(current_user, query)
        elif choice == "5":
            print("Blocked: Logs are append-only and cannot be overwritten or deleted!")
            log_action(current_user, "CLEAR_LOGS", "BLOCKED - Append-only rule")
        elif choice == "6":
            current_user = admin if current_user == customer else customer
        elif choice == "7":
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()