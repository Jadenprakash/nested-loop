word=input ("enter your word")
letter=input ("enter your character")
count=0
i=0
while i < len(word):
    if word [i]==letter:
        count=count+1
    i=i+1
print("I found the character ",count,"times")        

