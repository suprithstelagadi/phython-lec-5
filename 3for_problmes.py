#print[1,4,9,16,25,36,49,64,72,81] following list using loops

list =[1,4,9,16,25,36,49,64,72,81]
for el in list:
    print(el)
print("********************")

for i in range(len(list)):
    print(list[i])
print(len(list))
    
#search the input number from the tuple/list    
x=int(input("enter the number to be searched :"))
i=0
found =False
for i in range(len(list)):
    if list[i]==x:
        print("element found at index:",i)
        print("element is:",list[i])
        #print(f"Element {x} found at index {i}")
        found=True
        break
    else:
        i=i+1
               
if(found==False):
    print("Element not found in the list")
    
    
tuple =(1,2,3,4,4,54,4,6,9,8,7,8,9,90,10,2)
x=9
i=0
for el in tuple:
    if el == x:
        #print(f"Element {x} found at index {tuple.index(x)}")
        print("element found at index:",i)
        print("element is:",el)
        # break
    i+=1
