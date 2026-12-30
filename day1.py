#== and is
'''
== it's compare the two values
is :-it's compare the two objects in a same memory
'''
a=[2,3]
b=[2,3]
print(a==b)
print(a is b)

a=[8,9,7]
b=a
print(a is b)

a="python"
b="java"
print(a==b)
print(a is b)

'''
1. How Python runs
2. Variables and dynamic typing
3. Mutable and immutable types, must know
4. is and ==, must know
5. Type conversion and truthiness
6. Operators and short-circuiting
7. Strings and f-strings, must know
8. Slicing, must know
9. Loops, break, continue, pass and loop else
10. Shallow and deep copy, must know

'''
#python is compiled or interprested
'''
both are happen,cpython ,the standard version,first compiles the source code to bytecode ,
the python virtual machine execute the bytecode give the object 
because there is no sperate build step for us so people call it an interpreted language
'''

code=compile("2 + 3","example","eval")
print(type(code).__name__)
print(eval(code))

#variables and dynamic typing
# dynamic typed:-python is dynamic typed language not declare the variable type
#strong type:-python is strongly typed because not add the non related data types
x=9
print(x)

# y="yamuna"
# z=8
# print(y+z)

v=50
print(type(v).__name__)

y="python"
print(type(y).__name__)

#mutable and immutable
#mutable:-mutable object can change after it is created-list,set,dict
#immutable:-immutable object cannot:-int,float,tuple,str,bool

a=[9,6,5]
a.append(10)
print(a)

st="hello"
t=st
t+="python"
print(st)

#is and ==
#is:-is check whether both names point to the same object
#== check the two values are equal
h=[8,6,7,9]
g=[8,6,7,9]
print(h==g)
print(h is g)

#type conversion and truthiness
#which value are false in python
#false are zero,none, empty string these are give false and anything else is true
print(bool([]),bool(""),bool(None))
print(bool(0),bool("false"))
print(int("42")+1)

#Operators and short-circuiting
#how do and and or work in python
#and:- both condition are true return true
#or :- only one condition is return true
print("" or "guest")
print(0 and 10/0)

#string and f string
#why are strings immutable and how do you format them?
#string is immutable ,it cannot be change after creation
#string methods return new string ,f-string is readable and short
name="  yamuna"
clean=name.strip().title()
print(clean)

print(f"{clean} pays {1234.5:.2f}")
print("a,b,c".split(","))
print("-".join(["2026","12"]))

#slicing
#how does work
#slicing means item[start:stop:step] it's return the new sequence,negative position count from end
p="yamuna"
print(p[::-1])

print(p[-2:])

#Loops, break, continue, pass and loop else
#loop:- it is execute the repeated code
#break:-it is exit the entire loop even if the condition is true
#continue:- stop the current iteration move to next
#pass:-it's doe's nothing,place holder the future code
for n in [10,20,30,50]:
    if n==20:
        continue
    if n==50:
        break
    print(n)

for n in [1,5,7]:
    if n%2==0:
        break
else:
    print("no even number")   
    
#shallow copy and deep copy
#shallow copy:-shallow copy create a new outer object but shares the inner object
#deep copy:-deep copy also copie the inner object,it is also crete new outer object and crete new induvidual files  
import copy    
original=[[9,7],[5,3]]
shallow=original.copy()
deep= copy.deepcopy(original)
original[0].append(99)
print(shallow[0])
print(deep[0])
