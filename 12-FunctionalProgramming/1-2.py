
# takes two numbers from keyboard
n1 = input("Podaj cyfrę:")
n2 = input("Podaj drugą cyfrę:")
n1=int(n1)
n2=int(n2)

# define an anonymous function
mean = lambda x,y: (x+y)/2


# calculates arightmtic mean and print result
result = mean(n1,n2)
print(f"The arithmetic mean of {n1} and {n2} is{result}")