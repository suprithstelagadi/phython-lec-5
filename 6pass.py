#pass is a null statemenet that does nothing.it is used as placeholder for future code





# for i in range(10):   #it gives error


# print("program end ")



#  File "C:\Users\Suprith S Telagadi\OneDrive\Desktop\phyton\Lecture5\6pass.py", line 6
#     print("program end ")
#     ^^^^^
# IndentationError: expected an indented block after 'for' statement on line 4

for i in range(10):
    pass
print("program end ")  #to prevent error we use pass keyword



#to find the sum of first n naturalnumbers

x= int(input("enter the number :"))
sum=0
for i in range(1,x+1):
    sum=sum+i
print(sum)



#to find the sum of first n natural-numbers

x= int(input("enter the number :"))
i=1
sum=0
while(i<=x):
    sum=sum+i
    i=i+1
print(sum)



#factorial

num=int(input("enter  the number for finding the factorail:"))
fact=1
for num in range(num,0,-1):
    fact=fact*num
print(fact)







n=5
fact=1
i=1
while(i<=n):
    fact=fact*i
    i+=1
print(fact)



n=5
fact=1
for i in range(1,n+1):
    fact=fact*i
print(fact)