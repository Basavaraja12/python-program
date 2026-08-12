# # # TYPES OF VARIABLES:
# # # Instance variable
# # """Declaring variable using 'self' keyword. """

# # # 2. Global variables
# # """Declaring variable anywhere outside the class.
# # And it can be accessed anywhere. """
# # # 3. Local variables
# # """ Declaring the variable inside the methods/
# # fuctions. And it can't be accessed any where except
# # that method. """
# # # 4. Class variable 
# # """ declaring the variable inside the class. and accessed anywhere using class name. """
# # Types of methods:
# # #1.Instance methods.
# # """the most common method type - operates on a specificic object's data via self."""
# # """the method which contains self as a first impicit parameter is instance method. """
# # #Example: def display(self, a, b): "instance"
# # #############################################################
# # # Example for "CLASS MENTHOD""
# class Student:
#     clg_name = "BITM"
#     def __init__(self,name):
#      self.name = name

#     def change_clg_name(cls,new_name):
#      cls.clg_name = new_name

# Student1 = Student("krishna") 
# Student2 = Student("kitti") 
# print(Student1.clg_name, Student2.clg_name)

# Student.change_clg_name("BITM clg")
# print(Student1.clg_name, Student2.clg_name)

class MathOperation:
    @staticmethod
    def display(n):
        return n % 2 == 0
print(MathOperation.display(10))