
# Electricity Bill Calculation System
# Week 2 Assignment - CS Vision

print("===================================")
print("   ELECTRICITY BILL CALCULATION")
print("===================================")S

while True:

    try:
        units = float(input("\nEnter electricity consumption units: "))

        if units < 0:
            print("Invalid Input! Units cannot be negative.")
            continue

        # Calculate electricity bill using tariff slabs

        if units <= 100:
            bill = units * 1.50

        elif units <= 200:
            bill = (100 * 1.50) + ((units - 100) * 2.50)

        elif units <= 300:
            bill = (100 * 1.50) + (100 * 2.50) + ((units - 200) * 4.00)

        else:
            bill = (100 * 1.50) + (100 * 2.50) + (100 * 4.00) + ((units - 300) * 5.00)

        # Display final bill

        print("\n========== ELECTRICITY BILL ==========")
        print("Units Consumed :", units)
        print("Electricity Bill: Rs.", round(bill, 2))
        print("======================================")

    except ValueError:
        print("Invalid Input! Please enter numeric units.")
        continue

    # Ask user to calculate another bill

    choice = input("\nDo you want to calculate another bill? (yes/no): ")

    if choice.lower() != "yes":
        print("\nThank you for using Electricity Bill System!")
        break
