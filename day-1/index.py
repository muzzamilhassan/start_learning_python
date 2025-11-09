# print("hello world");
# name= "Alice";
# age= 30;
# print(f"My name is {name} and I am {age} years old."); # formatting strings



# name = input("What is your name?");
# print(f"Hello, {name}!");


# # operaters 
# x = 5;
# y = 3;
# print(x + y);
# print(x - y);
# print(x * y);
# print(x / y);
# print(x // y);
# print(x % y);
# print(x ** y);


# if x > y:
#     print(f"{x} is greater than {y}"); # indentation is important in python must use 4 spaces
# elif x < y:
#     print(f"{x} is less than {y}");
# else:
#     print(f"{x} is equal to {y}");


# a = int(input("Enter first number: "));
# b = int(input("Enter second number: "));
# # sum = a + b;
# if a > b:
#     sum = a + b + 5;
# else:
#     sum = a + b;
# print(f"The sum of {a} and {b} is {sum}");

# loops
# a = range(1, 11); # 1 to 10
# b = 5;
# for i in a:
#     print(f"{b} * {i} = {b * i}");

# a = int(input("Enter a number: "));
# for i in range(a,a*10+1,a):
#     print(f"{i} * {i//a} = {i}");

# strings in for loop
# uoh = "University of Hyderabad";
# for char in range(len(uoh)):
#     print(uoh[char]);
# for char in uoh:
#     print(char);



#// data structures 
#?? lists
# a = [1, 2, 3, 4, 5];
# print(a);
# print(a[0]);
# print(a[1]);
# print(a[2]);
# print(a[3]);
# print(a[4]);
# print(a[-1]);
# print(a[-2]);
# print(a[-3]);
# print(a[-4]);
# print(a[-5]);
# a.append(6);
# print("Appended list:", a);
# a.insert(2, 2.5);
# print("Inserted list:", a);
# a.extend([7, 8, 9]);
# print("Extended list:", a);
# a.remove(2.5);
# print("Removed list:", a);
# a.pop();
# print("Popped list:", a);
# a.index(4);
# print("Index of 4:", a);
# print(len(a));
# a.sort();
# print("Sorted list:", a);
# a.reverse();
# print("Reversed list:", a);
# a2 = a.copy();
# print("Copied list:", a2);
# a.count(4);
# print("Count of 4 in list:", a.count(4)); # returns the count of 4 in the list
# a.clear();
# print("Cleared list:", a);

# list questions 
# 1. Write a Python program to find the largest number in a list.
# lst = [3, 5, 2, 8, 1];
# largest = lst[0]; # assume first element is largest
# for num in lst: # iterate through the list
#     if num > largest: # compare each element with largest
#         largest = num; # update largest if current element is greater   
# print(f"The largest number in the list is {largest}"); # print the largest number

# ls = [3, 5, 2, 8, 1,-4, -10,-43];

# for i in ls:
#     if i < 0:
#         print(f"{i}");
# for i in ls:
#     if i > 0:
#         print(f"{i}")



# a = "hellow sir";

# print(hash(a));

# set triversing 
# triversing = {1, 2, 3,8,9,"hello", 4, 5};
# for i in triversing:
#     print(i);


# set methods 
# s = {1, 2, 3};
# s.add(4);
# print("Added set:", s);
# s.discard(2);
# print("Discarded set:", s);
# s.remove(4);
# print("Removed set:", s);
# s.pop();
# print("Popped set:", s);
# s.clear();
# print("Cleared set:", s);





# dictsonary 
# d = {
#     "name":"hellow",
#     1:32,
#     "class":"8th A"
# }
# # print(d["name"])
# d.update({1:43})
# print(d[1])


# exception handling
# try:
#     a = int(input("Enter first number: "));
#     b = int(input("Enter second number: "));
#     result = a / b;
#     print(f"The result of {a} divided by {b} is {result}");
# except Exception as e:
#     print(f"Error: {e}");
# else:
#     print("Execution completed.");
# finally:
#     print("Execution completed.");

# functions
# def greet(name):
#     print(f"Hello, {name}!")

# greet("Alice")
# greet("Bob")


# file handling 
# r = open("text.txt", "a") #append the text 
# r = open("text.txt", "w") #  create and wirte insdie teh file 
# r = open("no.txt", "x") #  just create a file

# r.write("hellow this file is nothing and nothing")
