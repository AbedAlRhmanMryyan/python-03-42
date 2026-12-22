num=int(input("Enter a number less than 25\n"))
if num>25:
	print("Error",end="\n")
elif num<25:
	sum = 25-num
	for i in range(sum+1):
		print("Inside the loop, my variable is",num+i)
		