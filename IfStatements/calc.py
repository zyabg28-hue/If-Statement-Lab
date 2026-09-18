equ = input("what is your equation?	")

num1, op, num2 = equ.split(" ")
num1 = int(num1)
num2 = int(num2)
def calculate(f,s,t):
	if s == "*":
		return(f * t)
	if s == "/":
		if t == 0:
			return("invalid input")
		else:
			return (f/t)
	if s == "+":
		return(f+t)
	if s == "-":
		return(f-t)


ans = calculate(num1,op,num2)
print(ans)
