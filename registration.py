class Registration:
	tuition = 50000
	
	def __init__(self, fname, lname, amount):
		self.firstname = fname
		self.lastname = lname
		self.amount_paid = amount

	def details(self):
		return f"Firstname: {self.firstname}, Lastname: {self.lastname}, Amount paid: {self.amount_paid}"
	def balance(self):
		self.balance = self.tuition - self.amount_paid
		return self.balance
	def balance_check(self):
		if self.balance == 0:
			return f"{self.firstname} Your outstanding balance is {self.balance} and you have no outstanding Fees!"
		else:
			return f"{self.firstname} Your outstanding balance is {self.balance} and are yet to be paid!"

joy = Registration("Joy", "James", 20000)
tom = Registration("Tom", "Cruise", 50000)

print(joy.details())
print(tom.details())

print(f"Joy's outstanding balance is: ", joy.balance())
print(f"Tom's outstanding balance is: ", tom.balance())

print(joy.balance_check())
print(tom.balance_check())

