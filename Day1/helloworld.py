print(type(10))
print(type(9.8))
print(type(3.14))
print(type(1+3j))
print(type(2))
print(type([1, 2, 3, 'c', 'd']))
print(type((1,2,3)))
print(type({'name':'afri','age':26}))
print(type({9.8, 3.14, 2}))

numbers = [1,2,3,4,5]
name = ('a','f','r','i','a')
person = {'name':'afri','age':26}
num_set = {1,2,3,4,5}

print(numbers)
print(name)
print(person)
print(num_set)

print(len(numbers))
print(len(name))
print(len(person))
print(len(num_set))

print(numbers[0])
print(name[0])
print(person['age'])
#print(num_set[0])  # Note: Sets are unordered, so this may not work as expected
print(1 in num_set)
print(20 in num_set)

numbers[0] = 10
print(numbers)

#name[0] = 'A'  # Note: Tuples are immutable, so this will raise an error
#print(name)

num_set.add(6)
print(num_set)

num_set.remove(3)
print(num_set)


name.count('a')
name.index('f')
print(name.count('a'))
print(name.count('f'))
print(name.count('r'))
print(name.count('1'))

print(name.add())

