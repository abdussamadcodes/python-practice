class Bankaccount:
    def __init__(self,owner,balance):
        self.owner=owner
        self.balance=balance


    def deposit(self,amount):
        if type(amount)==int:
            if amount>0:
                self.balance+=amount
                print(f"{amount} was successfully deposited on the account")
                return 
            else:
                print("deposit amount must be positive")
                return
        else:
            print("amount should be valid int")


    def withdraw(self,amount):
        if type(amount)==int:
            if(amount>0):
                if(amount>self.balance):
                    print("Insufficient balance. withdrawl amount must be less than or equal balance")
                    return
                else:
                    self.balance-=amount
                    print(f"{amount} was successfully withdrawed on the account")
                    return
            else:
                print("withdrawl amount must be positive")
                return 
        else:
            print("amount must be int")
            return 


    def account_info(self):
        print(f"the owner is: {self.owner} and the balance is {self.balance}")

first=Bankaccount("rahim",1000)
first.account_info()
first.deposit(200)
first.account_info()
first.withdraw(300)
first.account_info()
second=Bankaccount("korim",2000)
second.account_info()
second.deposit(800)
second.account_info()
second.withdraw(500)
second.account_info()
