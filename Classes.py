class dog:
    #Properties
    name = "cupcake"
    category = "mammal"


    def display(self):
        print("My name is ", self.name) 
        print("I am a", self.category)

dog1 = dog()
dog1.display()