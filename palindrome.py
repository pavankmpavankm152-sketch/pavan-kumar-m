num = int(input("Enter an integer: "))

if num % 2 == 0:
    print("The number is Even")
else:
    print("The number is Odd")

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print("The number is Not Prime")
            break
    else:
        print("The number is Prime")
else:
    print("The number is Not Prime")

temp = abs(num)
reverse = 0

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp = temp // 10

if num < 0:
    reverse = -reverse

print("Reverse of the number:", reverse)

temp = abs(num)
digit_sum = 0

while temp > 0:
    digit = temp % 10
    digit_sum = digit_sum + digit
    temp = temp // 10

print("Sum of digits:", digit_sum)

if num >= 0 and num == reverse:
    print("The number is a Palindrome")
else:
    print("The number is Not a Palindrome")
