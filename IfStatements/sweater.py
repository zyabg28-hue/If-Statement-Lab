temp = input("What is the high temperature today?")
temp = int(temp)
def calc(t):
	if t > 140:
		return("invalid input")
	elif t < 60:
		return("You need to bring a sweater")
	else:
		return("You do not need to bring a sweater")
ans=calc(temp)
print(ans)
