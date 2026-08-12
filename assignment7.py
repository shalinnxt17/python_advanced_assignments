class ElectricityBill:
    def calculate_bill(self, units):
        return units * 5


class Domesticbill(ElectricityBill):
    def calculate_bill(self, units):
        if units <= 100:
            return units * 5
        else:
            return 100 * 5 + ((units - 100) * 3)


class commercialbill(ElectricityBill):
    def calculate_bill(self, units):
        bill = units * 8
        tax = bill * 0.10
        return bill + tax


basebill = ElectricityBill()
dombill = Domesticbill()
combill = commercialbill()

units = 150

print("----------- Electricity Bills -----------")
print(f"Base electricity bill: {basebill.calculate_bill(units)}")
print(f"Domestic bill: {dombill.calculate_bill(units)}")
print(f"Commercial bill: {combill.calculate_bill(units)}")