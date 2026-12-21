tup = (1,)   #---> Single Tuple

tup2 = (1,2,3,4,5,"abc",3.14)  

# tup[2] =10 # tuples are immutable --->error

print(tup2[0:3])

t = (1,2,2,3,2, 4)

print(t.index(2))  #index of first occurance
print(t.count(2))  #tell number of occurances of a value
# Hello World 