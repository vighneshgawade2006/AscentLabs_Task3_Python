def calc_tip(bill, percent):
    return bill * percent / 100
def split(total, people):
    return total / people

while True:
 bill = float(input("Enter bill amount:"))
 percent = float(input("ente tip %:"))
 people = int(input("how many people?"))

 tip = calc_tip(bill, percent)
 total = bill + tip
 final = split(total, people)

 print("tip is:", tip)
 print("total bill is:", total)
 print("Each person pays:", round(final, 2))