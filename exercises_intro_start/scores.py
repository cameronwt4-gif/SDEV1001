## asking first of three questions and taking user input
print("What is your first test score?: ")
first_score = float(input())

## asking second question
print("What is your second test score?: ")
second_score = float(input())

## asking third question
print("What is your third test score?: ")
third_score = float(input())

##taking average of the three test scores
average = (first_score + second_score + third_score) / 3
average = round(average, 1)


print("Your test scores are: " + str(first_score) + ", " + str(second_score) + ", " + str(third_score))
print("Your average test score is: " + str(average))

