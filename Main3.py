#message = "hello how are you" take input ch = "h" how mcuh hs
mes = input("Enter a message")
ch = input("which letter do you want to see how much there is of")
j = 0
for i in mes:
    if ch == i:
        j = j+ 1
    
print(f"the letter {ch} in {mes} came up {j} time(s)")
 