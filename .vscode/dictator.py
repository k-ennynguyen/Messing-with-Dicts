# Create a graph
testDict = {0 :{1:100, 2:200, 3:300}}

# Print the graph "testDict"
# print(testDict) 
#
# Print the distance between switch 0 and its neighbor 1
# print(testDict[0][1])

testString = "0 1 100\n"

# Print the string "testString"
# print(testString)

newTestString = testString.strip()

# Print the string "newTestString"
# print(newTestString)

newerTestString = testString.split()

# Print the string "newerTestString"
# print(newerTestString)

switchUno = int(newerTestString[0])
switchDos = int(newerTestString[1])
switchDist = int(newerTestString[2])

# Convert newerTestString elements into int types and then print
# print(switchUno, switchDos, switchDist)
#
# Confirm conversion to int type by attempting operations
# print (switchUno * switchDos, switchDist)

switchTres, switchCuatro, switchDistDos = map(int, newerTestString)

# print(switchTres, switchCuatro, switchDistDos)

# How do you add an element to newerTestString?

# Doesn't work because append() changes the original list. Python strings are immutable, meaning the object's memory cannot be changed.
# if it changes the original, don't use =
# newestTestString = newerTestString.append("1000");

newerTestString.append("1000")
newestTestString = " ".join(newerTestString)

# print(newestTestString)
# print(type(newestTestString))

holderList = newestTestString.split()
holderList.extend(["10000", "100000"])
newesterTestString = " ".join(holderList)

# print(newesterTestString)

# partsOfDict = newesterTestString.split()
# newDict = {}
# newDict[partsOfDict[0]] = partsOfDict[1]
# newDict[partsOfDict[2]] = partsOfDict[3]
# newDict[partsOfDict[4]] = partsOfDict[5]
# print(newDict)

newerDict = list(map(int, newesterTestString.split()))

# print(newerDict)

# Try writing a script that opens config.txt, reads each line, 
# and builds the nested graph dictionary. When you're done, 
# print(graph[0]) should show {1: 100, 3: 200, 5: 80} — switch 0's three neighbors and their distances.

configFile = open("config.txt")
fileLineItem = configFile.readlines()
configFile.close()

print(fileLineItem)