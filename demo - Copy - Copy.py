# number1 = int(input("enter first number:"))
# number2 = int(input("enter second number:"))
# number3 = int(input("enter third number:"))
# larger = number1
# if number2 > larger:
#     larger = number2
# if number3 > larger:
#     larger = number3
# print("Larger number is: ",larger)
# print(f"Larger number is:{larger}")
# ########################################################################################################### 

# # write a python program for to check if the stack is empty or not, after inserting elements 10,20,30,40 and poping the all elements.

# stack = []

# stack.append(10)
# stack.append(20)
# stack.append(30)
# stack.append(40)

# print("stack after inserting:",stack)
# if stack:
#     print("popped:",stack.pop())
# if len(stack) == 0:
#        print("stack is empty")
# else: 
#    print("stack is not empty")
# ###########################################################################################################

# # write the python program to search the elements in stack.

# stack = []

# stack.append(10)
# stack.append(20)
# stack.append(30)
# stack.append(40)
# print("searching the element")
# if stack:
####################
#write the python program to add the elemenets if the queue is empty, or else print the elements inside the queue.
Queue = []
if len(Queue) == 0:
    print("Queue is empty ,Add the elements.")
    Queue.append(int (input("value1:")))
    Queue.append(int (input("value2:")))
    Queue.append(int (input("value3:")))
else:
    print("the present values in Queue:")
for i in Queue:
    print(i)
