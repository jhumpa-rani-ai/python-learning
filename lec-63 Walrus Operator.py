numbers = [1,2,3,4,5]

while(n :=len(numbers))>0:
    print(numbers.pop())


 # := ko Walrus Operator ya Assignment Expression kehte hain.

if (marks := int(input("Enter your marks: "))) >= 40:
    print("Congratulations! You are Pass.")
else:
    print("Sorry! You are Fail.")

print("Your Marks:", marks)


if (n := len("Python")) > 5:
    print(n)