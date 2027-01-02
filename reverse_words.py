s=input("Enter the string :" )
words=s.split()

#its check word in words and after that print it
for word in words :
    for i in range(len(word)-1,-1,-1):
        print(word[i],end="")
    print(end=" ")
