stock = [(20,5.50),(15,8.30),(37,3.85),(4,11.60)]
total= list(map(lambda x:sum(x),stock))
total1 = list(map(lambda x: x[0] * x[1],stock))
total1 = sum(total1)
print(total1)