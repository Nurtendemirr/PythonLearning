number = int (input("Enter a number: "))

if number <= 0:
    print("Please enter a number greater than 0!")
    exit()
elif number == 1:
    print([0])
elif number == 2:
    print([0,1])
else:

   fibonacci = [0,1]
   for i in range(2,number):
       next_number = fibonacci[i-1] + fibonacci[i-2]
       fibonacci.append(next_number)

   print(fibonacci)

