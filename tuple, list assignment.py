#------TUPLE functions and methods-------

#1st min()

# def smallest_number(a):
#     return min(a)

# b = (25, 10, 45, 5, 18)
# result = smallest_number(b)

# print("The smallest number is: ", result)


#2nd max()

# def max_num(i):
#     return max(i)

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))
# numbers = (a, b, c)
# print("Largest number is: ", max_num(numbers))


#3rd len()

# def tuple_length(a):
#     return len(a)

# b = (10, 20, 30, 40, 50)

# print("Length of tuple is:", tuple_length(b))


#4th count()

# def count_number(a, b):
#     return a.count(b)

# c = (10, 20, 10, 30, 10, 40)
# d = count_number(c, 10)
# print("Number of times 10 appears in the tuple is :  ", d)


#5th index()

# def find_index(a,b):
#     return a.index(b)

# c = (10, 20, 30, 40, 50)
# d = find_index(c, 30)
# print("Index of 30 is: ", d)


#6th sorted()

# def sort_marks(i):
#     return sorted(i)

# a = int(input("Enter first mark: "))
# b = int(input("Enter second mark: "))
# c = int(input("Enter third mark: "))

# marks = (a, b, c)

# print("Sorted marks:", sort_marks(marks))


#-----LIST add new item -------

#1st append()

# def add_name(a, b):
#     a.append(b)
#     return a

# students = ["Aman", "Rohan", "Vikas"]
# new_name = input("Enter a new student name: ")
# print(add_name(students, new_name))


#2nd insert()

# def add_student(students, position, name):
#     students.insert(position, name)
#     return students

# names = ["Aman", "Rohan", "Vikas"]
# pos = int(input("Enter position: "))
# new_name = input("Enter student name: ")
# print(add_student(names, pos, new_name))


#3rd  extend()

# def extend_list(a, b):
#     a.extend(b)
#     return a

# num1 = [10, 20, 30]
# num2 = [40, 50, 60]
# result = extend_list(num1, num2)
# print(result)



#----LIST deleting items------

#1st del()

# def delete_item(a, b):
#     del a[b]
#     return a

# nums = [10, 20, 30, 40, 50]
# print(delete_item(nums, 2))


#2nd

# def remove_number(a, b):
#     a.remove(b)
#     return a

# nums = [10, 20, 30, 40, 50]

# print(remove_number(nums, 30))


#3rd pop()

# def pop_num(a,b):
#     return a.pop(b)
  
# num= [10, 20, 30, 40, 50]
# print("The original list:  ",num)
# print("The required number:  ",pop_num(num,2))





#-----LIST functions and method------

#1st len()

# def list_length(a):
#     return len(a)

# nums = [10, 20, 30, 40, 50]
# print("Length of list:", list_length(nums))


#2nd count()

# def count_number(a, b):
#     return a.count(b)

# nums = [10, 20, 10, 30, 10, 40]
# print("number of times 10 appears:  ", count_number(nums,10))


#3rd index()

# def index_num(a,b):
#     return a.index(b)

# nums=[10, 20, 30, 40, 50]
# print("The list is", nums)
# print("The index of 30 is:  ", index_num(nums,30))


#4th sorted()

# def sorted_list(a):
#     return sorted(a)

# nums=[50,30,10,20,40]
# print("The original list:  ",nums)
# print("The sorted list:  ",sorted_list(nums))


#5th sort()

# def sort_list(a):
#     a.sort()
#     return a

# nums=[50,30,10,20,40]
# print("The list is:  ",sort_list(nums))


#6th min()

# def smallest_number(a):
#     return min(a)

# nums = [50, 30, 10, 20, 40]
# print("The smallest number is: ", smallest_number(nums))


#7th  max()

# def largest_number(a):
#     return max(a)

# nums = [50, 30, 10, 20, 40]
# print("The largest number is:", largest_number(nums))


#8th

def reverse_list(a):
    a.reverse()
    return a

nums = [50, 30, 10, 20, 40]
print("The reversed list is:", reverse_list(nums))