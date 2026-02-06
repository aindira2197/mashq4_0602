class Animal:
    def __init__(self, name):
        self.name = name

    def sound(self):
        print("Hayvon tovush chiqaradi")


class Dog(Animal):
    def sound(self):
        print(f"{self.name} vov-vov deydi")


dog = Dog("Reks")
dog.sound()
