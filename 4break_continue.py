i=1

while (i<=5):
    print(i)
    if (i==3):
        break
    i=i+1
print("end of loop")



#break is used to terminate the loop when encountered

#continue:terminates execution in the current iteration 
# & continue execution of the loop with the next iteration.






i=0
while (i<=5):
    if (i==3):
        i += 1
        continue  #skip ; when i==3 continue will work ie,it skip's     
    print(i)       #print and i++ statements and directly go to while condition again
    i=i+1
print("@@@@@")   #it skip 's 3 and print 0,1,2,4,5








#print odd numbers
i=0
while (i<=100):
    if (i%2==0):
        i+=1
        continue
    print(i)
    i=i+1
print("end ####################################################")    





#print even numbers
i=0
while (i<=100):
    if (i%2!=0):
        i+=1
        continue
    print(i)
    i=i+1
print("end")