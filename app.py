age = 20
age = 30
is_online = False
print("Hello world ")
print(age)
list = [1,3,5,7]
print(list[2:3])
# take user input
# byear = input("What is your Birth Year? ")
# age = 2025 - int(byear)
# print("your age is " + str(age))

# if (age >= 20 and age <= 30):
#     print('Your just starting your life')
# elif (age > 30):
#     print(f'Let get your life together man. You are now {age}')

def birthday(s, d, m):
    # Write your code here
    count = 0
    i = 0
    while i < len(s) - 1 - m:
        print(s[i:i+m])
        result = sum(s[i:i+m])
        if result == d:
            count += 1
        i += 1
            
    return count
print(birthday([1,2,1,3,2], 3, 2))
# print(10.0 / 3.0)