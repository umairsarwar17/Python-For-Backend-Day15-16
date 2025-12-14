#A list is a container that stores multiple values in one variable.
fruits = ["apple", "mango", "banana"]
numbers = [10, 20, 30, 40]
mixed = ["hello", 100, True, 3.14]
print(fruits)
'''
2. List Features
Ordered (indexing: 0,1,2,…)
Changeable (you can update)
Allow duplicates
Can store mixed data types
'''
fruits[0] # apple
fruits[1] # mango
fruits[1] = "orange" #for updating any element
print(fruits[-1])  # cherry  for negative index 

 # list slicing 
numbers = [10,20,30,40,50]
print(numbers[1:4])  # [20, 30, 40]
#change value its muteable 
fruits[1] = "blueberry"
# Adding Items
fruits.append("orange")
fruits.insert(1, "kiwi")
#Removing Items
fruits.remove("banana")
fruits.pop(2)
#Looping Through Lists
for item in fruits:
    print(item)
'''
| Method       | Description       |
| ------------ | ----------------- |
| `.append()`  | Add item at end   |
| `.insert()`  | Add item at index |
| `.remove()`  | Remove by value   |
| `.pop()`     | Remove by index   |
| `.clear()`   | Clear all         |
| `.sort()`    | Sort the list     |
| `.reverse()` | Reverse items     |
| `.count()`   | Count items       |
'''

