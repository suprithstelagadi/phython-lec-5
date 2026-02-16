count = 1
while count <= 5:
    print("Hello, World!")
    count += 1
print(count)


i=1
while(i<=3):
    print("hai")
    i=i+1
print(i)
print("*****")


#prit the number from 1 to 10
i=1
while(i<=10):
    print(i)
    i+=1
print("!!!!!!!!!!!!!!!!!!!!!")   
    
a=10
while(a>=1):
    print(a)
    a=a-1
print("@@@@@@@@@")


b=1
while(b<=100):
    print(b)
    b+=1
print("########")

c=100
while(c>=1):
    print(c)
    c=c-1
print("@@@@@@@")


#print the multiplication table of a number n
#3,6,9,12,15 so on 30 for n=3


q=1
while(q<=10):
    print(3*q)
    q+=1
print("!!!!")




#same code implemented  as for n
num=int(input("enter  the value of n:"))
t=1
print("multipliction table as follows:")
while(t<=10):
    print(num*t)
    t=t+1
print("!!!!!!!!!")





#accsing them using index

nums =[1,4,9,16,25,36,49,64,81,100]

e=0
xxx= len(nums)
print("length of the list is: ",xxx)

yyy=xxx-1

while(e<=yyy):
    print(nums[e])  
    e=e+1
print("@@@")
 

# while(e<=(len(nums)-1)):       while(e < len(nums)):
#     print(nums[e])
#     e=e+1
# print("@@@@")   

#search for number x in the give tuple


tuple =(1,4,9,16,25,36,49,64,81,100)
x=int(input("enter the number to be searched:"))
index=0
found=False
while(index<len(tuple)):
    if(tuple[index]==x):
        print("number found at index:",index)
        print("number  is :",tuple[index])
        found=True
        break
    index=index+1
if(found==False):
    print("number not found in the tuple")
print("@@@@")



#above code without break statement
tuple1 =(1,4,9,16,25,36,49,64,81,100,36,222,111)
qn=0
number1=int(input("enter the number to be searched"))
while(qn<len(tuple1)):
    if(tuple1[qn] == number1):
        print("number found at index:",qn)
        print("number  is :",tuple1[qn])
    else:
        print("number finding")    
    qn=qn+1    
print("number not found")      