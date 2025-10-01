# Write a program to return addition of number in 2 diffrent lists
# Then display the list thats square of number of another list use map function
Num1 = [2,4,7,3]
Num2= [3,4,8,2]
additionofnumbers = map(lambda x,y:x+y,Num1,Num2) # Using Lambda Function 
print(list(additionofnumbers))
def caluclatesquare (num): 
    return num * num
numberset = (1,6,7,3,9)
result = map(caluclatesquare,numberset) # Cheking and calculating the square of numbers
print( list (result))