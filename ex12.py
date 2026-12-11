km = float(input("Enter km: "))
hour = int(input("Enter hour (0-23): "))

fare = 100 + (40 * km)

if hour >= 22 or hour < 6:
    fare = fare * 1.20

print(f"Fare: Rs {fare}")