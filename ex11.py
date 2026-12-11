matric = float(input("Enter Matric %: "))
inter = float(input("Enter Inter %: "))
entry = float(input("Enter Entry test marks: "))

if (matric >= 60 and inter >= 50) or entry >= 70:
    print("Eligible")
else:
    print("Not eligible")