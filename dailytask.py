# import re
# def validate_password(password):
#     p=r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[!@#$%^&*])(?!.*\s).{8,}$'
#     if re.match(p,password):
#         return"password is valid"
#     else:
#         return"invalid password"
# word=input("enter the password")
# print(validate_password(word))

# def validate_password(pwd):
#     if len(pwd)<8:
#         print("Password must be at least 8 characters long")
#     elif " " in pwd:
#         print("Password should not contain spaces")
#     elif not any(ch.isupper() for ch in pwd):
#         print("Password must have atleast  one uppercase letter")
#     elif not any(ch.islower() for ch in pwd):
#         print("Password must have atleast  one lowercase letter")
#     elif not any(ch.isdigit() for ch in pwd):
#         print("Password must have atleast  one digit")
#     elif not any(ch in "!@#$%^&*" for ch in pwd):
#         print("Password must have atleast  one special character (!@#$%^&*)")
#     else:
#         print("valid password")
# password=input("Enter a password:")
# validate_password(password)


# Given a list L = [1, 2, 3, 4], write a Python program
# to create a new list where each element is equal to
# the sum of all other elements of the list (excluding the current element).
# Example Output:
# Input: [1, 2, 3, 4]
# Output[9,8,7,6]

# L = [1, 2, 3, 4]
# total = sum(L)
# new_list = [total - x for x in L]
# print("Input:", L)
# print("Output:", new_list)

# Given a list of numbers L = [2, 3, 4, 5, 6, 7],
# write a Python program to find all possible combinations of elements whose sum is equal to 9.
# Example Output:
# Input: [2, 3, 4, 5, 6, 7]
# Output:
# [2, 7]
# [3, 6]
# [4,5]
# [2,3,4]
# L = [2, 3, 4, 5, 6, 7]
# target = 9
#
# print("Input:", L)
# print("Output:")
# for i in range(len(L)):
#     for j in L[i+1:]:
#         if L[i] + j == target:
#             print([L[i], j])
# for i in range(len(L)):
#     for j in range(i+1, len(L)):
#         for k in range(j+1, len(L)):
#             if L[i] + L[j] + L[k] == target:
#                 print([L[i], L[j], L[k]])


def flatten_list(lst):
    flat = []
    for item in lst:
        if isinstance(item, list):
            flat.extend(flatten_list(item))  # Recursively flatten
        else:
            flat.append(item)
    return flat

# # Example:
nested = [1, [2, [3, [4, 5]], 6], 7]
print(flatten_list(nested))
