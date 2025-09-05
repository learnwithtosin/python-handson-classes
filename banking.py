import random

class BankAccount:
	promo_prize = 2000

	def __init__(self, name, amount, haspromo= False):
		if haspromo:
			amount += self.promo_prize
		
		self.name = name
		self.balance = amount
		self.number = random.randint(10000, 99999)
		self.isfreeze = False
	
	def freeze(self):
		self.isfreeze = True
		print(f"This account: {self.name} with number: {self.number} is frozen and cannot perform transactions at this time!")

	def unfreeze(self):
		self.isfreeze = False
		print(f"congratulations {self.name} your account has been unfrozen")

	def add_user(self):
		return f"Account Name: {self.name}, Account Balance: {self.balance}, Account Number: {self.number}" 

	def deposit(self, amount):
		if self.isfreeze:
			print(f"This account: {self.number} is frozen and cannot perform transactions at this time!")
			return 
		elif amount > 0:
			self.balance += amount
			self.message("sms", f"Credit: Your deposit of {amount} was successful and your new balance is {self.balance}")
			return f"Your new balance is: {self.balance}"
			
		else:
			return "Invalid amount!"

	def withdraw(self, amount):
		if self.isfreeze:
			print(f"This account: {self.number} is frozen and cannot perform transactions at this time!")
			return
		elif amount <= 0:
			return "Invalid amount!"
		elif amount > self.balance:
			return "Insufficient balance!"
		else:
			self.balance -= amount
			self.message("mail", f"Debit: Your withdrawal of {amount} was successful and your new balance is {self.balance}")
			return "success"
	def transfer(self, receiver, amount):
		if self.isfreeze:
			print(f"This account: {self.number} is frozen and cannot perform transactions at this time!")
			return
		elif self.balance >= amount and amount > 0:
			self.balance -= amount
			self.message("mail", f"Debit: Your transferred {amount} and your new balance is {self.balance}")
			receiver.balance += amount
			self.message("sms", f"Credit: Your received {amount}  and your new balance is {self.balance}")
			return "transfer successful"

	def message(self, message_type, alert):
		if message_type == "sms":
			print(f"SMS to {self.name}: {alert}")
		elif message_type == "mail":
			print(f"Email to {self.name}: {alert}")
		else:
			print(f"No message alerts selected for {self.name}")


		
	

aaron = BankAccount("Aaron", 1000, True)
jesse = BankAccount("Dami", 2000)

jesse.freeze()
aaron.freeze()

jesse.unfreeze()
aaron.unfreeze()

print(jesse.add_user())
print(aaron.add_user())

print(jesse.deposit(1000))
print(aaron.deposit(500))

print(jesse.withdraw(2000))
print(aaron.withdraw(1000))

print(jesse.transfer(aaron, 1000))
print(aaron.transfer(jesse, 500))


