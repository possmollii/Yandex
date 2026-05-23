def is_palindrome(sentence):
    low_sent = sentence.lower().split(' ')
    split_sent = ''.join(low_sent)
    rev_sent = split_sent[::-1]
    if rev_sent == split_sent:
        return True
    else:
        return False
    


# Должно быть напечатано True:
print(is_palindrome('А роза упала на лапу Азора'))
# Должно быть напечатано False:
print(is_palindrome('Не палиндром'))