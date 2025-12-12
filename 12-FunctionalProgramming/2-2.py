#Unsorted list:
names = [
   'James',
   'Emily',
   'William',
   'Olivia',
   'Benjamin',
   'Sophia',
   'Henry']
print(sorted(names, key = lambda x: len(x), reverse=False))