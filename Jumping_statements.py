#Jumping statements

#break - Terminates the Iteration
for i in range(1,11):
    if i==7:
        break
    print(i,end=' ')

#Continue - Skips and current iteration & moves to the next iteration
for i in range(1,11):
    if i%2==0 or i%4==0:
        continue
    print(i,i,sep='+')

#pass - Does nothing,acts as placeholder and execution continues normally.

for i in range(1,11):
    if i%2==0 or i%4==0:
        pass
    print(i,end='')
    
    


