total_miles=total_gallons=0
while True:
	gallons= float(input("Enter gallons used(-1 to end): "))
	miles=float(input("Enter miles driven: "))
	if miles == -1:
		break

	mpg= miles/ gallons
	print(f"MPG for this tank: {mpg:.2f}")
	total_miles+= miles
	total_gallons += gallons

if total_gallons :
	print(f"Combined MPG: {total_miles/total_gallons:.2f}")
else:
	print("No data entered.")
