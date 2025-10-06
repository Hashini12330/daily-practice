thislist = ['apple', 'banana', 'mango', 'cherry']
# print(', '.join(thislist), end='.')

thislist.append('jumbo')
print(thislist)

del thislist[1]
print(thislist)

thislist.pop(2)
print(thislist)