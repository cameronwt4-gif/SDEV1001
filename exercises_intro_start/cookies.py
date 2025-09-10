##asking how many cookies and storing to variable
print("How many cookies did you eat?: ")
cookies = input()
cookies = int(cookies)

##displaying number of cookies eaten
print("You ate " + str(cookies) + " cookies")

##turning into float for calculation.
cookies = float(cookies)

##making new variable to store calculation
calories = cookies * 75

##printing result
print("Which is equal to: " + str(calories) + " calories")