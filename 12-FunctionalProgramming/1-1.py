def mean(x,y):
   x=int(x)
   y=int(y)
   wynik=(x+y)/2
   return wynik

# takes two numbers from keyboard
n1 = input("Podaj cyfre nr1")
n2 = input("Podaj cyfre nr2")

# calculates arightmtic mean and print result
result = mean(n1,n2)
print(f'The arithmetic mean of the numbers {n1} and {n2} is {result}')