# 4
letter_=["A","B","C","D","E","F","G","H","I","J","K","L","M"]
even_index =[]
odd_index =[]
a=0
while a < 12:
    if a%2 ==0:
       even_index.append(letter_[a])
    else:
        odd_index.append(letter_[a])
    a=a+1
print(even_index,odd_index)
