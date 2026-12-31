#3.Given a character, check if it's a vowel or consonant. Assume the input is always in lowercase. 
# A vowel if the input is a, e, i, o, u; otherwise, it's a consonant. 




ch = input("Enter a character:")

if ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u':
    print("Vowel")
else:
    print("Consonant")
