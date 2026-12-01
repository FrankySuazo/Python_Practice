# Write code below 💖
class BankAccount:
  def __init__(self, first_name, last_name, account_id, account_type, pin, balance):
    self.first_name = first_name
    self.last_name = last_name
    self.account_id = account_id
    self.account_type = account_type
    self.pin = pin
    self.balance = balance

  def deposit(self, amount):
    self.balance += amount
    return self.balance 

  def withdraw(self, amount):
    self.balance -= amount
    return amount

  def display_balance(self):
    print(f"Current balance: ${self.balance:.2f}")

#Testing through terminal 
franky = BankAccount('franky', 'suazo', 123456, 'Checking', 2134, 76000)
franky.deposit(96)
franky.withdraw(25)
franky.display_balance()
