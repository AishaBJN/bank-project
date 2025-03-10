import csv
import os

class BankAcount():
 def __init__(self, balance_checking = 0.0 , balance_saving = 0.0):
     
     self.balance_checking = balance_checking
     self.balance_saving = balance_saving
       
     if not os.path.exists("bank_data.csv") or os.stat("bank_data.csv").st_size == 0:
            with open("bank_data.csv", "w", newline="")as file:
                writer = csv.writer(file)
                writer.writerow(["account_id","first_name","last_name","password","balance_checking","balance_saving"])
   
 def generate_account_id(self):
        try: 
            with open("bank_data.csv", "r")as file:
                reader = csv.reader(file)
                data = [row for row in reader if row and row[0].isdigit()]
                if len(data) > 1:
                    last_id = int(data[-1][0]) 
                    return str(last_id + 1)
                else:
                    return "10001"
        except FileNotFoundError:
            return "error file not found"
 def add_new_customer(self):
      account_id = self.generate_account_id()
      first_name = input("Enter first name: ")
      last_name = input("Enter last name: ")
      password = input("Enter password: ") 
      balance_checking = self.balance_checking
      balance_saving = self.balance_saving
    
      with open("bank_data.csv", mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([account_id, first_name, last_name, password,balance_checking,balance_saving])

 def log_in(self):
        account_id = input("please enter your id: ").strip()
        password = input("please enter your password: ").strip()

        try: 
          with open("bank_data.csv", "r") as file:
            reader = csv.reader(file)
            for row in reader:
                if row and row[0] == account_id and row[3] == password:
                     print(f"welcome {row[1]} ")
                     return True
            print("invalid id or password")
        except FileNotFoundError:
          print("No customer records found. Please register first")
          return False  


if __name__ == "__main__":
     bank = BankAcount()
     print("Wellcome, what would like to do? ")
     while True:
         costumer_action = input("choose an action: add, login, exit: ")
         if costumer_action == "add":
             bank.add_new_customer()
         elif costumer_action == "login":
             bank.log_in()
         elif costumer_action == "exit":
             exit()
    
