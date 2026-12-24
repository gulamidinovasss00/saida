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


fayl_aty = input("Файлдын атын киргизиңиз (мисалы, notes.txt): ").strip()

try:
  with open(fayl_aty, "r", encoding="utf-8") as fayl:
    mazmunu = fayl.read()
    print("\n--- Файлдын мазмуну ---")
    print(mazmunu)
except FileNotFoundError:
  print("Файл табылган жок. Атын туура жазганыңызды текшериңиз")