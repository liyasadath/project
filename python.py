print("hello")
print(5)

''' 
name = "kavya"
age = 22
print(name)
print(age)

#datatypes

#integer
a=10
#float
b=10.5
#complex
c=3 + 4j
#string
d="python"
#boolean
e=True

print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
print(type("kavya"))

#type conversion
x="100"
print(type(x))

print(int(x))
print(float(x))

#input
name = input("enter your name")
print("hello",name)
age=int(input("enter your age"))

a=10
b=3
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a**b)
print(a%b)
print(a//b)

print(a>b)
print(a<b)
print(a==b)
print(a!=b)

print(True and False)
print(True or False)


#operator
num = int(input("enter a number:"))

if num>0 :
 print("positive")
elif num==0 :
 print("zero") 
else:
 print("negative") 
 '''

#strings
name = "Python Programming"
print(type(name))
print(len(name))
print(name.upper())
print(name.lower())
print(name.replace("Python","Java"))
print(name.split()) 

print(name[0]) 
print(name[0:6]) 
print(name[::3])

for i in range(1,10,2):
    print(i)

#lists
fruits=["apple","orange","mango"]
print(type(fruits))

fruits.append("banana")
fruits.insert(1,"grapes")
fruits.remove("orange")
fruits.pop()
print(fruits)

fruits.sort()
print(fruits)

print(fruits[0:2])

#Tuples

data=(10,20,30)
print(data)
print(data[0])

d=list(data)
print(d)

d.append(40)
e=tuple(d)
print(e)

#sets

numbers={1,2,3,4,4}
numbers.add(5)
print(numbers)
set1={1,2,3}
set2={3,4,5}

print(set1.union(set2))
print(set1.intersection(set2))
print(set2.difference(set1))

#dictionaries

student={
    "name":"kavya",
    "age":"25",
    "city":"kochi"
}

print(student["name"])

print(student.keys())
print(student.values())
print(student.items())

student.update({"age":26})

print(student)



