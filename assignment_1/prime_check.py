num = int(input("Enter a number: "))
c=0
if num <= 1:
    print(f"{num} is not a prime number.")
else:
    sq_root = (int(num**0.5)+1)
    for i in range(2,sq_root):
        if num % i == 0:
            c=c+1
            break
    
    if c>0:
        print(f"{num} is not a prime number.")
    else:
        print(f"{num} is a prime number.")
