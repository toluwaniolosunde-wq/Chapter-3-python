number=int(input("Enter a positive integer: "))
new=number
while new>0:
	digit= new % 10
	print(digit, end=" ")
	new=new // 10