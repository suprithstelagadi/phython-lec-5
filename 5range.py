#range funt returns the sequence of numbers,starting from default (0) and 
# increment by 1(by default) and stops before the specified number





#range(5) = 0,1,2,3,4 as o/p  for this one start=0,end =5,step=1




# range(stop)
# range(start, stop)
# range(start, stop, step)


print(list(range(5)))         # [0, 1, 2, 3, 4]
print(list(range(2, 7)))      # [2, 3, 4, 5, 6]
print(list(range(1, 10, 2)))  # [1, 3, 5, 7, 9]
print(list(range(10, 1, -2))) # [10, 8, 6, 4, 2]



seq = range(5)

for i in seq:
    print(i)  # 0, 1, 2, 3, 4


for i in range(10):
    print(i)  # 
print("@@@@@@@@@@@")   

 
    
list =[1,2,34,4,4,4,2,5,6,67,7]
i=0
for i in range(len(list)):        #stop
    print(list[i])     
print("@@@@@@@@@@")   
 
 
 
 
    
tuple=(1,2,3,4,4,5,3,6,6,67,8,91,10)

for i in range(2,len(tuple),2):    #start,stop,step
    print(tuple[i])    #3 4 3 6 8 10
    
    
print("$$$$$$$$$$$$$$$$$$$$$$$$$$")

for i in range(10):   #range(stop)    
    print(i)      #0-9
    

for i in range(2,10):   #range(start,stop)
    print(i)        #2-9
    

for i in range( 2,10,2):   #range(start,stop,step)
    print(i)      #2,4,6,8
    
 
 
 
 
 
 #even and odd   
    
for i in range(10):
    if(i%2==0):
        print(i)  #0,2,4,6,8
        print("it is even number")
        
    else:
        print(i)  #1,3,5,7,9
        print("it is odd number")
        
        
        


        
#even
for i in range(2,101,2):
     print(i)  
     
    
#odd
for  i in range(1,100,2):
    print(i)
print("%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%")




#print the number from 1 to 100
for i in range(1,101):  
    print(i)
    
print("^^^^^^^^^^^^^^^^^^^^^^^^^")   
    
for i in range(100,0,-1):
    print(i)
   
print("^^^^^^^^^^^^^^^^^^^^^^^^^")   


#multiplication table    
x=int(input("eneter the number:"))
   
for i in range(1,11):
    val=i*x
    print(val) 