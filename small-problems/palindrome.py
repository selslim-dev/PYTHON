def palindrome():
    word = input("Enter a word: ")
    length = len(word)
    is_palindrome = 1

    for i in range(length // 2):
        if word[i] != word[length - 1 - i]:
            is_palindrome = 0
            break

    if is_palindrome == 1:
        print("The entered word is a palindrome")
    else:
        print("The entered word is not a palindrome")


palindrome()
