''' 
types of functions :
1.predefine 
2.user define
3.lamda
4.recursive
5.generator


'''
x = int(input('Enter the number: '))


def fizz_buzz(n):

    for i in range(n+1):
        if i % 3 == 0 and i % 5 == 0:
            print("fizzbuzz")
        elif i % 3 == 0:
            print("fizz")
        elif i % 5 == 0:
            print("buzz")
        else:
            print(i)


fizz_buzz(x)




def single_nums(nums):
    result = 0
    for i in nums:
        result ^= i;
    return result

nums = [4, 1, 2, 1, 2]

print(nums)
s = set(nums)
print(s)
nums = list(s)
print(nums)
print(single_nums(nums))


def reverse(s):
    s = list(s) 
    i, j = 0 , len(s) -1
   
    while i<j:
        s[i], s[j] = s[j], s[i] 
        i += 1
        j -= 1
    return ''.join(s)

s  = input('Enter a String: ') 
print(reverse(s))

