class Employee:
    def __init__(self,name , id):
        self.name = name
        self.id = id

class programmer(Employee):
    def __init__(self , name , id , lang):
        super().__init__( name , id)
        self.lang = lang

rohan = Employee("Roshan Das ","420")
harry = Employee("harry","2345","python")
print(harry.name)
print(harry.id)
print(harry.lang)