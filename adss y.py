class Animal:
    def eat(self):
        print("Жаныбар тамак жейт")


class Dog(Animal):
    def bark(self):
        print("Ит урот")

class Cat(Animal):
    def meow(self):
        print("Мышык мыйы дейт")

dog = Dog()
cat = Cat()

dog.eat()   
cat.eat()   
dog.bark()  
cat.meow()