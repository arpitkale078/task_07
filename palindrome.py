

# sent1 = 'A man, a plan, a canal: Panama'

#-----checkPalindrom(sent1)-----

sent1 = 'a man, a plan, a canal: Panama'

if sent1:

    sent1 = sent1.replace(':', '').replace(',', '').replace(' ', '').lower()


    rev_palindrome = sent1[::-1]

    if sent1 == rev_palindrome:
        print("This is Palindrome")
    else:
        print("This is Not Palindrome")

else:
    print("String is empty")

print("sent1 =", sent1, type(sent1))
print("rev_palindrome =", rev_palindrome, type(rev_palindrome))
