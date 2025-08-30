### Class:- 
    Class is a blueprint for creating objects.

    ex: 
    class Student:
        name = "karan kumar"

    
    // crating objects(instance)...
    s1 = Student()
    print(s1.name)



### Constructor:- 
    All calsses have a function called **__init__()**, which executed the object is being initiated.

    Ex:- 
        class Student:

            # Default constructor...
            def __init__(self):
                print("Default contructor called.")

            # parameterized constructor...
            def __init__(self, name, marks):
                self.name = name
                self.marks = marks
        
        s1 = Student("Biswajit", 89)
        print(s1.name, s1.marks)


        '''The self parameter is a reference to the current instance of the class, and is used to access variables that belongs to the class.'''


### Static Methods:- 
    Methods that don't use the self parameter (work at class level)
    Ex:- 
        class Student:
            @staticmethod   #decorator
            def college(){
                print("ABC College");
            }

        
        ** Decorators allow us to wrap another function in order to extend the behaviour of the wrapped function, without permanenetly modifying it. **


### Four major pillars of OOPS:- 

## Abstraction:- 
    Hiding the implementation details of a class only showing the essential features to the user.

## Encapsulation:- 
    Wrapping data and funtions into a single unit(object).

