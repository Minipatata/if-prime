prime_num=int(input("Please enter any desired number of your choice:"))
counter=0
for i in range(1,prime_num+1):
    if prime_num%i==0:
        counter=counter+1
if counter==2:
    print("Your number is a prime number")
else:
    print("Your number is not a prime number")