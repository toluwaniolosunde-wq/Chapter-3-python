number= int(input("Enter a number: "))
second_number= int(input("Enter another number: "))
if number == second_number:
	print("These numbers are equal.")
else:
	if number > second_number:
		print(number," is larger than ", second_number)
	else:
		print(second_number," is larger than ", number)