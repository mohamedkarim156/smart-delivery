import copy


# 1. DeliveryAddress Class
class DeliveryAddress:

    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return f"{self.building_number} {self.street}, {self.city}"


# 2. Shipment Class
class Shipment:

    def __init__(self, tracking_code, description, weight,
                 delivery_fee, destination):

        self.__tracking_code = tracking_code
        self.description = description
        self.weight = weight
        self.__delivery_fee = delivery_fee
        self.destination = destination

    # Tracking Code - Read Only
    @property
    def tracking_code(self):
        return self.__tracking_code

    # Description - Read/Write
    @property
    def description(self):
        return self.__description

    @description.setter
    def description(self, value):
        if value:
            self.__description = value
        else:
            raise ValueError("Description cannot be empty")

    # Weight - Read/Write
    @property
    def weight(self):
        return self.__weight

    @weight.setter
    def weight(self, value):
        if value > 0:
            self.__weight = value
        else:
            raise ValueError("Weight must be greater than zero")

    # Delivery Fee - Read Only
    @property
    def delivery_fee(self):
        return self.__delivery_fee

    # Destination - Read/Write
    @property
    def destination(self):
        return self.__destination

    @destination.setter
    def destination(self, value):
        self.__destination = value

    # Estimated Cost
    @property
    def estimated_cost(self):
        return self.__delivery_fee + (self.__weight * 5)

    # Update Delivery Fee
    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self.__delivery_fee = new_fee

    # Print Shipment
    def print_shipment(self):
        print("--- Tracking Code:")
        print(self.tracking_code)
        print("Description:", self.description)
        print("Weight:", self.weight, "KG")
        print("Delivery Fee:", self.delivery_fee, "EGP")
        print("Destination:", self.destination.get_full_address())
        print("Estimated Cost:", self.estimated_cost, "EGP")


# 3. DeliveryCenter Class
class DeliveryCenter:

    def __init__(self):
        self.__shipments = [None] * 10
        self.__count = 0

    # Indexer
    def __getitem__(self, index):
        if 0 <= index < self.__count:
            return self.__shipments[index]
        return None

    def __setitem__(self, index, value):
        if 0 <= index < self.__count:
            self.__shipments[index] = value

    # Add Shipment
    def add_shipment(self, shipment):
        if self.__count < 10:
            self.__shipments[self.__count] = shipment
            self.__count += 1
            return True
        return False

    # Search Shipment
    def search_shipment(self, code):
        for i in range(self.__count):
            if self.__shipments[i].tracking_code == code:
                return self.__shipments[i]
        return None


# 4. Main Program
def main():

    center = DeliveryCenter()

    # Read 3 Shipments
    for i in range(3):

        print(f"\nEnter Shipment {i + 1} Data")

        code = input("Tracking Code: ")
        description = input("Description: ")
        weight = float(input("Weight: "))
        fee = float(input("Delivery Fee: "))

        city = input("City: ")
        street = input("Street: ")
        building = int(input("Building Number: "))

        address = DeliveryAddress(city, street, building)

        shipment = Shipment(
            code, description, weight, fee, address
        )

        if center.add_shipment(shipment):
            print("Shipment added successfully.")
        else:
            print("Delivery Center is full.")

    # Print All Shipments
    print("\n--- All Shipments")

    for i in range(3):
        center[i].print_shipment()
        print()

    # Search Shipment
    search_code = input("Enter a tracking code to search: ")

    found = center.search_shipment(search_code)

    if found:
        print("Shipment found:",
              found.tracking_code, "-", found.description)
    else:
        print("Shipment not found.")

    # Demonstrate Copy Behavior
    print("\n--- Address Copy Demonstration")

    address1 = DeliveryAddress("Cairo", "Tahrir Street", 15)

    address2 = copy.copy(address1)

    address2.city = "Alexandria"

    print("Original Address:", address1.get_full_address())
    print("Copied Address:", address2.get_full_address())


if __name__ == "__main__":
    main()