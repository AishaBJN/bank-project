import csv
import os

class NewCoustumer():
 def __init__(self,balance_checking = 0.0 , balance_saving = 0.0):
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
            return "10001"
        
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

class Login(NewCoustumer):
 def __init__(self, balance_checking=0, balance_saving=0):
        super().__init__(balance_checking, balance_saving)
        self.account_id = None
        self.password = None
        self.balance_checking = 0.0  
        self.balance_saving = 0.0
 def log_in(self):
       
        account_id = input("please enter your id: ").strip()
        password = input("please enter your password: ").strip()

        try: 
          with open("bank_data.csv", "r") as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
             if row and row[0] == account_id and row[3] == password:
                     print(f"welcome {row[1]} ")
                     self.account_id = account_id
                     self.password = password
                     self.balance_checking = float(row[4])
                     self.balance_saving = float(row[5])
                     print(f"your balance is: checking {self.balance_checking}  saving {self.balance_saving}")
                     return True
             
        except FileNotFoundError:
          print("No customer records found. Please register first")
          return False
        

 def withdraw(self):
    if not self.account_id:
        print("Please log in first before withdrawing.")
        return False

    try:
        with open("bank_data.csv", 'r', newline='') as file:
            reader = csv.reader(file)
            data = list(reader) 

        for i, row in enumerate(data):
            if row and row[0] == self.account_id:
                checking_balance = float(row[4]) 
                savings_balance = float(row[5])

                account = input("Choose the account you want to withdraw from (checking or saving): ").strip().lower()
               

                if account == "checking":
                     amount = float(input("Enter amount to be withdrawn: "))
                     if checking_balance >= amount:
                        checking_balance -= amount
                        self.balance_checking = checking_balance 
                        data[i][4] = str(checking_balance) 

                        print(f"your new chicking balance is {checking_balance}")
                     else:
                        print("your balace is less than your amount")
                        return False

                elif account == "saving":
                    amount = float(input("Enter amount to be withdrawn: "))
                    savings_balance = float(row[5])  
                    if savings_balance >= amount:
                        savings_balance -= amount
                        self.balance_saving = savings_balance
                        data[i][5] = str(savings_balance)  

                        print(f"your new savings balance: {savings_balance}")
                    else:
                        print(" your balace is less than your amount")
                        return False
                else:
                    print("Invalid input. Please enter 'checking' or 'saving'")
                    return False

       
        with open("bank_data.csv", "w", newline='') as file:
            writer = csv.writer(file)
            writer.writerows(data)

        return True 

    except ValueError:
        print("Invalid input. Please enter a valid number")
        return False
    


 def deposit(self):
    if not self.account_id:
        print("Please log in first before deposite")
        return False

    try:
        with open("bank_data.csv", 'r', newline='') as file:
            reader = csv.reader(file)
            data = list(reader) 

        for i, row in enumerate(data):
            if row and row[0] == self.account_id:
                checking_balance = float(row[4])
                savings_balance = float(row[5]) 

                account = input("Choose the account you want to deposit from (checking or saving): ").strip().lower()
                amount = float(input("Enter amount to be deposit: "))
                
                
                if amount <= 0:
                    print(" amount must be greater than 0")
                    return False

                if account == "checking":
                    checking_balance = float(row[4])  
                    checking_balance += amount
                    self.balance_checking = checking_balance
                    data[i][4] = str(checking_balance)  
                    print(f"your new chicking balance is {checking_balance}")

                elif account == "saving":
                    savings_balance = float(row[5]) 
                    savings_balance += amount  
                    self.balance_saving = savings_balance
                    data[i][5] = str(savings_balance) 
                    print(f"your new savings balance is: {savings_balance}")

                else:
                    print("Invalid input. Please enter 'checking' or 'saving'")
                    return False

       
        with open("bank_data.csv", "w", newline='') as file:
            writer = csv.writer(file)
            writer.writerows(data)

        return True 

    except ValueError:
        print("Invalid input. Please enter a valid number")
        return False



 def transfer(self):
  if not self.account_id:
        print("Please log in first before you transfer")
        return False

  try:
        with open("bank_data.csv", 'r', newline='') as file:
            reader = csv.reader(file)
            data = list(reader) 

        for i, row in enumerate(data):
            if row and row[0] == self.account_id:
                checking_balance = float(row[4])
                savings_balance = float(row[5]) 
                transfer_from = input("Choose the account you want to transfer from (checking or saving): ").strip().lower()
                amount = float(input("Enter amount to be transfer: "))
                if amount <= 0:
                    print(" amount must be greater than 0")
                    return False
                
                if transfer_from == "checking":
                    if checking_balance >= amount:
                        checking_balance -= amount
                        savings_balance += amount
                        self.balance_checking = checking_balance
                        self.balance_saving = savings_balance
                        data[i][4] = str(checking_balance)  
                        data[i][5] = str(savings_balance)
                        print(f"your new  balance is checking: {checking_balance} , saving: {savings_balance} ")
                    else:
                        print("checking balance is less than amount")

                elif transfer_from == "saving":
                    if savings_balance >= amount:
                        savings_balance -= amount
                        checking_balance += amount
                        self.balance_checking = checking_balance
                        self.balance_saving = savings_balance
                        data[i][4] = str(checking_balance)  
                        data[i][5] = str(savings_balance)
                        print(f"your new  balance is checking: {checking_balance} , saving: {savings_balance} ")
                    else:
                        print("saving balance is less than amount")
                else:
                    print("Invalid input. Please enter 'checking' or 'saving'")
                    return False
                  

        with open("bank_data.csv", "w", newline='') as file:
            writer = csv.writer(file)
            writer.writerows(data)

        return True 
                

  except ValueError:
     
     print("Invalid input. Please enter a valid number")
     return False 
 


if __name__ == "__main__":
     add_costumer = NewCoustumer()
     costumer_login = Login()
     print("Wellcome, what would like to do? ")
     while True:
         costumer_action = input("choose an action: add, login, exit: ")
         if costumer_action == "add":
             add_costumer.add_new_customer()
         elif costumer_action == "login":
             if costumer_login.log_in():
                 while True:
                     nex_action = input("choose an action: withdraw - deposit - transfer - logout: ").strip()
                     if nex_action =="withdraw":
                        costumer_login.withdraw()
                     elif nex_action =="deposit":
                         costumer_login.deposit()
                     elif nex_action == "transfer":
                         costumer_login.transfer()
                     elif nex_action == "logout":
                         break
                     else:
                         print("invaild input please try again")
         
         elif costumer_action == "exit":
             exit()
    
