t = input("What is the time?   ")
def main(t):
	h, m = t.split(":")
	h = int(h)
	m = int(m)
	convert(h,m)
def convert(h,m):
	if h>12:
		print("keep waiting")
		return
	m = m/60
	test = h+m
	calc(h,m,test)
def calc(h,m,test):
	if test < 8 and test > 7:
		print ("breakfast time")
	else:
		print ("keep waiting")
main(t)
