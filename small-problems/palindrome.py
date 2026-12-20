def palindrome(word):
    input = input("Enter a word:")
    length = len(word)
    palindrome = 1

    for i in (range(length / 2)):
        if word[i] != word[length - 1 - i]:
            palindrome = 0
            break

    if(palindrome == 0):
        print("The entered word is a palindrome")
    else:
        print("The entered word is not a palindrome")


palindrome()