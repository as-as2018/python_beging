print("Sipmle Intrest Program")
p = float(input("Enter the Principal Amount: "))
r = float(input("Enter the Rate of Intrest: "))
t = float(input("Enter the Time in years: "))
# si = (p * r * t) / 100
# print("The Simple Intrest is: ", si)

def calculate_simple_interest(principal, rate, time):
    return (principal * rate * time) / 100
# Example usage
simple_interest = calculate_simple_interest(p, r, t)
print("The Simple Interest is: ", simple_interest)