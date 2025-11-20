principal= float(input("Enter principal: "))
rate= 0.07

for years in range(1,31):
	principal *= (1+rate)
	print(f"Year {year}: {principal:,2}")