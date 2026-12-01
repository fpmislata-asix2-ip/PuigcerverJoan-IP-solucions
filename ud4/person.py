class Person:
    def __init__(self, name : str, age : int):
        self.name = name
        self.age = age

    def is_adult(self):
        return self.age >= 18

    def __repr__(self):
        return f"Person(name={name},age={age})"



if __name__ == "__main__":
    name = input("Introdueix el nom: ")
    age = int(input("Introdueix l'edat: "))

    p = Person(name, age)
    print("Es major d'edat?:", p.is_adult())
    print("Representació:", p)
