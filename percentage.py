#take marks as user input
print("lets see the avarage of your marks")
english=int(input ("english:"))
math=int(input("math:"))
history=int(input("history:"))
art=int(input("art:"))
#lat's calculate the precantage of the marks
sum= english+math+history+art
print("the sum of english math history and art is", sum)

prec=(sum/400)*100

print(end="prcentage mark=")
print(prec)