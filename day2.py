name = "Vishnu Dutt Mishra"
age = 19
print(name,age, sep="\n")
# sep="\n" for new line

name = "Vishnu Dutt Mishra"
age = 19
print(name,age, sep="\n")
# sep="\n" for new line

age = 19
pi = 3.14
name = "Vishnu Dutt Mishra"
result_pass=True
print(type(age))
print(type(pi))
print(type(name))
print(type(result_pass))


a=float(input("enter a number"))
b=float(input("enter another number"))
print("addition of two given numbers is=", a+b)
print("subtraction of two given numbers is=", a-b)
print("modulus of two given numbers is=", a%b)

num=float(input("enter a number"))
if num>100:
    print("number is greater than 100")
else:
    print("number is not greater than 100")

num=float(input("enter a number"))
if num>0:
    print("number is positive")
else:
    print("number is negative")



num=float(input("enter a number"))
if num%2==0:
    print("number is even")
else:
    print("number is odd")

number1 =float(input("enter a number"))
number2 =float(input("enter second number"))
if num1>num2:
    print("number 1 is greater")
else:
    print("number 2 is greater")
#it can add data from the previous programs

def add(a,b):
    print("sum=", a+b)
add(3,5)

num=float(input("enter a number"))
if num>0:
    print("number is positive")
if num==0:
    print("number is zero")
else:
    print("number is negative")

    


name=["shivam", "vishnu", "rajat"]
print(name)


name=["vishnu","shivam"]
name.append("pankaj")
print(name)
# .append is used to add data to the list

names=["shivam", "vishnu", "rajat", "raj"]
for u in names:
    print(names)
for name in names:
    print(name)   
# this is a common mistake where ever name is replaced in every line
#can use anything in place of h

names=["shivam", "vishnu", "rajat", "raj"]
for u in names:
    print(names)
for name in names:
    print(name)   
# this is a common mistake where ever name is replaced in every line
#can use anything in place of h

t=(1,"vishnu")
print(t)
# t stands for truple in which we can add char num together

for i in range(1,10):
    print("5 X" , i , " = " , 5*i)

for i in range(1,20):
    if i % 2 == 0:
        print(i)


total_sum=(sum(range(1,101)))
print(total_sum)


fruits=["banana","apple","mango","orange","tomato"]
for fruit in fruits:
    print(fruit)  
print(len(fruits))
print("total fruits:", len(fruits))
print(sum(len(item) for item in fruits))

# len used to find length
#print(sum(len(item) for item in fruits))  to add all the characters

fruits=["banana","apple","mango","orange","tomato"]
fruits.remove("apple")
fruits.remove("mango")
fruits.remove("orange")
print(fruits) 
    

name=["vishnu","shivam"]
name.append("pankaj")
print(name)

num=[8,4,986,3,5]
num.sort()
print(num)
print(max(num))
print(sum(num))
#num.sort()   to arrange is accending order
#print(sum(num))   to add numbers
#print(max(num))   to find max numner

num=[8,4,986,3,5]
num.sort(reverse=True)
print(num)
tuple=(2 , "vishnu" , 55 , "mishra")
print(tuple[1])
print(tuple.count(5))
print("index of 55 tuple: ", tuple.index(55))
new_list = list(tuple)
print(new_list)
#num.sort(reverse=True)    for arrange is decending order
#new_list = list(tuple)    for arange a tuple into list

num = {50,20,30,40,10}
num.add(60)
print(sorted(num))
#{} are use in set
#sorted is used to arrange in assending in sets

print('"hello python')

num=int(input("enter a number"))
square=num*num
print(square)

num1=int(input("enter first number"))
num2=int(input("enter second number"))
num3=int(input("enter third number"))
average=(num1+num2+num3)/3
print(average)

with open("name.txt","r") as file:
    content=file.read()
    print(content)

with open("name.txt","w") as file:
    file.write("Vishnu Dutt Mishra")


with open("name.txt","r") as file:
    content=file.read()
    print(content)

file = open("DirtyPolitics.txt", "r")
data = file.read()
print(data)

with open("DirtyPolitics.txt","w") as file:
    file.write("melody")


file = open("DirtyPolitics.txt", "r")
data = file.read()
print(data)

file = open("sonamvangchuk.txt", "r")
data = file.read()
print(data)

with open("sonamvangchuk.txt","w") as file:
    file.write("cockroachjantaparty")


file = open("sonamvangchuk.txt", "r")
data = file.read()
print(data)

class student:
    def __init__(self,name,age):
        self.name=name 
        self.age=age

    def display(self):
     print("Student Name:",self.name) 
     print("Age:",self.age)
        
s1=student("vishnu",19)
s2=student("raj",20)
s1.display()
s2.display()

class student:
    def __init__(self,name,age,roll):
        self.name=name 
        self.age=age
        self.roll=roll

    def display(self):
     print("Student Name:",self.name) 
     print("Age:",self.age)
     print("roll:",self.roll)
        
s1=student("vishnu",19,2501220100242)
s2=student("raj",20,2501220100215)
s1.display()
s2.display()

class student:
    def display(self):
        print("Student name:",self.name)
        print("Roll no:",self.roll)
        print("Marks:",self.marks)
        print("Course:",self.course)
        print("xxxxxxxxxxxxxxxxxxxxxxx")

s1=student()
s2=student()

s1.name="vishnu"
s1.roll=25012201000
s1.marks=400
s1.course="Btech"

s2.name="raj"
s2.roll=25012201001
s2.marks=500
s2.course="Btech"

s1.display()
s2.display()

