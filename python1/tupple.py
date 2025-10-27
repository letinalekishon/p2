#1. numbers = (10, 20, 30, 40, 50)Add 60 to the end,Replace 30 with 35.
numbers = (10, 20, 30, 40, 50)


numbers_list = list(numbers)
numbers_list.append(60)        
numbers_list[numbers_list.index(30)] = 35   

numbers = tuple(numbers_list)
print(numbers)



#2. values = (15, 5, 30, 25, 10) arrange the elements in ascending order.


values = (15, 5, 30, 25, 10)
values_list = list(values)
values_list.sort()

values = tuple(values_list)
print(values)


#3. fruits = ("apple", "banana", "cherry", "banana", "mango", "banana")
#Count occurrences of "banana",Remove all occurrences of "banana".
fruits = ("apple", "banana", "cherry", "banana", "mango", "banana")

count_banana = fruits.count("banana")
print("No bananas:", count_banana)


fruits_list = list(fruits)
fruits_list = [fruit for fruit in fruits_list if fruit != "banana"]
fruits = tuple(fruits_list)

print("After removal:", fruits)


#4. names = ("Alice", "Bob", "Charlie", "David") Reverse the order of elements using sort method.
names = ("Alice", "Bob", "Charlie", "David")

names_list = sorted(names, reverse=True)
names = tuple(names_list)

print(names)

#5. colors = ("red", "blue", "green")add "yellow" at index 1,Extend with ["purple", "orange"]
colors = ("red", "blue", "green")

colors_list = list(colors)
colors_list.insert(1, "yellow")            
colors_list.extend(["purple", "orange"])   

colors = tuple(colors_list)
print(colors)
