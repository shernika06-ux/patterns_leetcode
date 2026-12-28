n=5
for i in range(n):
    for j in range(i, n):
        print("*", end=" ")
    print()

#n=5
#for i in range(n): ==> here it takes the values  o 1 2 3 4 
    #for j in range(i,n): ==> here it takes the i as i=0 in the first iteration and then j=n as n=0 1 2 3 4
    #as it does not mean indexing as from o to 4 or 1 to 4 like that it is based on count as 1 to 4 means 3 star count like that 
        #print("*", end=" ")
    #print()
