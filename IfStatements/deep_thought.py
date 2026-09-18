Guess = input("What is the answer to life, the universe, and everything?")

def Calculate(Guess):
	if Guess.isdigit():
		Convert = int(Guess)
		if Convert == 42:
			return("true")
	elif type(Guess) == str:
		String = Guess.lower()
		String = String.replace(" ","-")
		if String == "fourty-two":
			return("true")

	else:
		return("false")

Test = Calculate(Guess)
print (Test)
