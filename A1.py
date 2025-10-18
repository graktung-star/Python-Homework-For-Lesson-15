a = int(input("How much is your bill in £ ? "))
b = int(input("How much have you paid? "))

def due (b,a):
    return b - a

print("Your change is £", due(b,a))