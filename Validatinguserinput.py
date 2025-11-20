passes=0
total=0
while True:
	total+=1
	choice=int(input("Enter 1 or 2: "))
	if choice in (1,2):
		passes+=1
		break
		print("Invalid choice. Please try again.")
failures=total-passes
print("Passes: ",passes, " Failures: ", failures)