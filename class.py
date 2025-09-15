# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def info(self):
        return f"{self.brand} {self.model}"


# Child class (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        super().__init__(brand, model)   # call parent constructor
        self.os = os
        self.storage = storage

    # Encapsulation: private method
    def __secret_code(self):
        return "1234"

    def get_storage(self):
        return f"{self.storage}GB"

    def unlock(self, code):
        if code == self.__secret_code():
            return "Phone unlocked 🔓"
        return "Wrong code 🚫"


# Create objects
phone1 = Smartphone("Apple", "iPhone 14", "iOS", 256)
phone2 = Smartphone("Samsung", "Galaxy S23", "Android", 512)

# Test outputs
print(phone1.info())        # Apple iPhone 14
print(phone1.get_storage()) # 256GB
print(phone1.unlock("1234"))  # Phone unlocked 🔓
print(phone2.unlock("0000"))  # Wrong code 🚫
