from abc import ABC, abstractmethod

class Petcare(ABC):
    def __init__(self, hospitalname, pets):
        self.hospitalname = hospitalname
        self.pets = pets

    @abstractmethod
    def get_treatedpets(self):
        pass


    @abstractmethod
    def set_treatedpets(self):
        pass

    @abstractmethod
    def files(self):
        pass


class Hospital1(Petcare):
    def __init__(self, hospitalname, pets, treatedpets):
        super().__init__(hospitalname, pets)
        self.__treatedpets = treatedpets    # private attribute

    def info(self):                 # same method name as Football
        print(f"Hospital Name: {self.hospitalname}, Pets: {self.pets}, Treated Pets: {self.__treatedpets}")

    def get_treatedpets(self):            # getter — read private data
        return self.__treatedpets

    def set_treatedpets(self, new_amount):
        if new_amount >= 0:
            self.__treatedpets = new_amount
            print(f"Score updated to {self.__treatedpets}")
        else:
            print("Score cannot be negative.")

    def files(self):
        file = open("hospital.txt", "w")
        file.write(f"=== Hospital: {self.hospitalname}===\n")
        file.write(f"Pets in the hospital: {self.pets}\n")
        file.write(f"Pets already treated: {self.__treatedpets}")
        file.close()
        print("Hospital stats saved on file!")


class Hospital2(Petcare):
    def __init__(self, hospitalname, pets, treatedpets):
        super().__init__(hospitalname, pets)
        self.__treatedpets = treatedpets   

    def info(self):                 # same name, different output
        print(f"Hospital Name: {self.hospitalname}, Pets: {self.pets}, Treated Pets: {self.__treatedpets}")

    def get_treatedpets(self):
        return self.__treatedpets

    def set_treatedpets(self, new_amount):
        if new_amount >= 0:
            self.__treatedpets = new_amount
            print(f"Score updated to {self.__treatedpets}")
        else:
            print("Score cannot be negative.")

    def files(self):
        file = open("hospital.txt", "a")
        file.write(f"\n\n=== Hospital: {self.hospitalname}===\n")
        file.write(f"Pets in the hospital: {self.pets}\n")
        file.write(f"Pets already treated: {self.__treatedpets}")
        file.close()
        print("Hospital 2 stats saved on file!")

h1input = input("Enter a hospital name\n: ")
h2input = input("Enter second hospital name: ")

h1  = Hospital1(h1input,  0, 0)
h2 = Hospital2(h2input, 0, 0)

while True:
    print("\n1. Set Hospital 1 Pets\n2. Set Hospital 2 Pets\n3. Set Hospital 1 Treated pet\n4. Set Hospital 2 Treated pets\n5. Print hospital stats on computer\n6. Display Info\n")
    choices = input("Enter your choice: ")

    if choices == "1":
        petnum = int(input("Enter a number for pets: "))
        h1.pets = petnum
    
    elif choices == "2":
        petnum = int(input("Enter a number for pets: "))
        h2.pets = petnum
    
    elif choices == "3":
        petnum = int(input("Enter a number for treated pets: "))
        h1.set_treatedpets(petnum)
    
    elif choices == "4":
        petnum = int(input("Enter a number for treated pets: "))
        h2.set_treatedpets(petnum)

    elif choices == "5":
        for files in (h1, h2):
            files.files()
            print()
   
    elif choices == "6":
        for information in (h1, h2):
            information.info()
            print()
    
    else:
        print("Invalid choice. Enter 1, 2, 3, 4, 5 or 6.")