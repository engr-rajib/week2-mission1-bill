customer_name = input("Enter the Customer Name: ")
billed_month = input("Enter the billing month: ")
consumed_unit = int(input("Enter the total consumed unit: "))

slab = ["1-75 unit", "76-200 unit", "201-300 unit", "more than 300 unit"]
slabwise_unit = [0.0, 0.0, 0.0, 0.0]
slabwise_tariff = [5.0, 7.0, 8.0, 10.0]
slabwirse_bill = [0.00, 0.00, 0.00, 0.00]
total_bill = 0.00
demand_charge = 50.00
vat_rate = 5
vat_amount = 0.00
grand_total = 0.00
index = 0

if consumed_unit < 0:
    print("Consumed Unit must be either 0 or positive value. Try again later with valid value.")
else:
    print()
    print("------------------------------------------")
    print(f"Electricity Bill")
    print("------------------------------")
    print(f"Customer Name: {customer_name}")
    print(f"Billing Month: {billed_month}")
    print(f"Consumed Unit: {consumed_unit}")
    print("------------------------------------------")
    print("------------------------------------------")
    if consumed_unit <= 75:
        slabwise_unit[index] = consumed_unit
    elif consumed_unit > 75 and consumed_unit <= 200:
        slabwise_unit[index] = 75
        index = index + 1
        slabwise_unit[index] = consumed_unit - 75
    elif consumed_unit > 200 and consumed_unit <= 300:
        slabwise_unit[index] = 75
        index = index + 1
        slabwise_unit[index] = 125
        index = index + 1
        slabwise_unit[index] = consumed_unit - (75+125)
    else:
        slabwise_unit[index] = 75
        index = index + 1
        slabwise_unit[index] = 125
        index = index + 1
        slabwise_unit[index] = 100
        index = index + 1
        slabwise_unit[index] = consumed_unit - (75+125+100)

    for i in range(index + 1):
        slabwirse_bill[i] = slabwise_unit[i] * slabwise_tariff[i]
        total_bill = total_bill + slabwirse_bill[i]
        print(
            f"{slab[i]} => {slabwise_unit[i]:.2f} x {slabwise_tariff[i]:.2f} = {slabwirse_bill[i]:.2f}")
    print("------------------------------------------")
    print(f"Total Bill: {total_bill:.2f}")
    print(f"Demand Charge: {demand_charge:.2f}")
    print("------------------------------------------")
    total_with_dc = total_bill + demand_charge
    print(f"Total including DC: {total_with_dc:.2f}")
    vat_amount = total_with_dc * vat_rate / 100
    print(f"VAT ({vat_rate}%): {vat_amount:.2f}")
    print("------------------------------------------")
    grand_total = total_with_dc + vat_amount
    print(f"Grand Total (amount to be paid): {grand_total:.2f}")
    print()
