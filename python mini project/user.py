#USER.PY
class User:
    def __init__(self, name, role):
        self.name = name
        self.role = role

    def can_view_all_logs(self):
        return False


class Customer(User):
    def __init__(self, name, balance=5000, min_balance=500, daily_limit=10000):
        super().__init__(name, "Customer")
        self.balance = balance
        self.min_balance = min_balance
        self.daily_limit = daily_limit
        self.withdrawn_today = 0

    def deposit(self, amount):
        if amount <= 0:
            return False, "Blocked: Invalid deposit amount"
        self.balance += amount
        return True, f"Deposited {amount}. Balance: {self.balance}"

    def withdraw(self, amount):
        if amount <= 0:
            return False, "Blocked: Invalid withdrawal amount"
        if self.withdrawn_today + amount > self.daily_limit:
            return False, "Blocked: Daily withdrawal limit exceeded"
        if self.balance - amount < self.min_balance:
            return False, "Blocked: Minimum balance rule violated"
        self.balance -= amount
        self.withdrawn_today += amount
        return True, f"Withdrew {amount}. Balance: {self.balance}"


class Admin(User):
    def __init__(self, name):
        super().__init__(name, "Admin")

    def can_view_all_logs(self):
        return True