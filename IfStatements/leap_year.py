answer = input("Year?")
year = int(answer)
def Calc(yr):
	if yr%4 == 0:
		if yr%100 == 0:
			if yr%400 == 0:
				return("Leap Year")
			else:
				return("Not a Leap Year")
		else:
			return("Leap Year")
	else:
		return("Not a Leap Year")
ans = Calc(year)
print(ans)
