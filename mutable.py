#1)Variables and data types:-variable is a container store the data values
#data type:-it's define the which type of value store the variable
name="yamuna"
age=39
study="MCA"
print(name)
print(age)
print(study)

names="bapuji"
ages=25
city="srikakulam"
print(type(names))
print(type(ages))
print(type(city))

#2)list:-it is collection of the defferent data types store the one variable .
'''
list is mutable
it's maintain the order
it is enclosed with in the square brackets
'''

arr=["yamuna",34,"sql"]
arr.append("django")
print(arr)

lis=[1,2,3,4,5]
lis.append(6)
lis.remove(4)
print(lis)

#3)tuple:-it is looks like list but connot modify the after creation
'''
it is immutable
it maintain the order
it is enclosed with in the parenthesis
'''

num=(10,20)
print(num[0])
# num[0]=5
print(num)

#4)set:-it is one of the data type it is store the unique values
'''
not maintain the order
enclosed with in the querly brackets
'''
s={5,3,5,6,6,7}
print(s)
n=[5,5,6,7,7]
print(set(n))

#5)dictionary:-it is also one the data type it store items key and value pairs
dic={"name":"yamuna",
     "age":64,
     "city":"hyd"
     }
print(dic)
dic["email"]="yamuan@gmail.com"
print(dic["email"])
print(dic)

students={
    "Rahul":68,
    "sagar":45,
    "kiran":78
    
}
for name ,marks in students.items():
    print(name,marks)
    
#6)Mutable and immutable
# mutable:- mutable means it can be changeable:list,set,dictionary
# immutable:-immutable means it cannot be changeable :int,float,tuple,bool,str

a=[1,2]
b=a
b.append(3)
print(a) 

b=a
b=a.copy()
print(b)

a=[3,4,5]
b=a.copy()
b.append(3)
print(a)
print(b)