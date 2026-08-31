class Bankaccount:
    def __init__(self,owner,balance):
        self.owner=owner
        self.balance=balance
    def deposit(self,amount):
        if type(amount)==int:
            if amount>0:
                self.balance=amount
                return 
            else:
                print("deposit amount must be positive")
                return
        else:
            print("amount should be valid int")
        