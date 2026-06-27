# Name
# phn
# email
# transactions:[{},{}]
# add_transaction()
# list_transaction()
# summary()


class ExpenceTracker:
    def __init__(self,name,phone,email):
        self.name = name
        self.phone = phone
        self.email = email
        self.transaction = []
    def add_transaction(self,amount=None,category=None,description=None):
        self.transaction.append({"amount":amount,"category":category,"description":description})
    def list_transaction(self):
        print(self.add_transaction)
    def summary(self):
        total_expence = 0
        for transaction in self.transaction:
            total_expence+=transaction["amount"]
        print("total expence",total_expence)
        category_summary = {}
        for transaction in self.transaction:
            category = transaction["category"]
            amount = transaction["amount"]
            if category in category_summary:
                category_summary[category]+=amount
            else:
                category_summary[category]=amount
        print("category summary",category_summary)
expence = ExpenceTracker("Anu","1234567890","anu@gmail.com")
expence.add_transaction(amount = 200,category="food",description="breakfast")
expence.add_transaction(amount = 500,category="travel",description="bus ticket")
expence.list_transaction()
expence.summary()
