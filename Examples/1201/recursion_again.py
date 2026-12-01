'''
    Recursion 2

    Special Thanks: Bailey, Dusty, Michael R, Cole, Santa Claus
'''

# recursive method that validates palindromes
# returns True or False
def is_palindrome(word):
    print(word)
    # base: once we get to the middle we'll be done
        # odd: 1 letter
        #even: 0 letters
    if len(word) <= 1:  # alt: if len == 0 and len == 1)
        return True
    
    # look at the first and last letter to see if same
    if word[0] == word[-1]:
        new_word = word[1:-1]
        return is_palindrome(new_word) # do it again with the next letters (+1 and -1)
    else:
        return False

# binary search for t on my_list
# returns index of t or -1 if not found
def binary_search(my_list, t):
    # get target value, and a sorted list
    # get middle of list
    if (len(my_list) == 0):
        return -1

    mid = len(my_list) // 2
    
    print(f" {my_list}")
    print(f"{t} <,==,> {my_list[mid]}?")
    
    #base: found item
    # t==: found it!
    if (my_list[mid] == t):
        return mid

    
    # if t compared to middle is <, ==, > :
    if t < my_list[mid]:
        # t<: binary search on the left
        new_list = my_list[0:mid]
        index = binary_search(new_list, t)
    elif t > my_list[mid]:
        # t>: binary search on the right
        new_list = my_list[mid + 1:]
        index = binary_search(new_list, t)

    if index == -1:
        return -1
    elif t > my_list[mid]:
        index = mid + index + 1
    
    # something to do with res
    print(f"m:{mid}, idx:{index}")
    return index
    

# binsearch tests
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 100, 200, 500, 1002]
t = 99
index = binary_search(nums, t)
print(nums)
print(f"We found {t} at index {index}")

        
'''
# palindrome tests
#word = "rar"
#word = "racecar"
#word = "wasitacaroracatisaw"
#word = "randomword"
word = "abcdfdfcba"
test = is_palindrome(word)
print(f"'{word}' is palindrome? -> {test}")
'''
