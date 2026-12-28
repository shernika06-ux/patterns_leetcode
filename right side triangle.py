n=5
for i in range(n):
    for j in range(i,n):
        print(" ", end=" ")
    for j in range(i+1):
        print("*", end=" ")
    print()

#n=5
#for i in range(n): ==> takes 0 first
 #   for j in range(i,n): ==> takes 0 first as i and n as 0 1  2 3 4 
  #      print(" ", end=" ") ==> same concept of decreasing right triangle space
   # for j in range(i+1): ==> as i=0 and 1 as 0+1=1 star in the start after printing the space
    #    print("*", end=" ")
    #print()


#output

#         * 
#       * * 
#     * * * 
#   * * * * 
# * * * * * 