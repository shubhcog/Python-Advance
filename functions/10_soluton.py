def factorial_of_number(num):
    if num == 1: 
        return num
    
    return num * factorial_of_number(num - 1)

print(factorial_of_number(5))