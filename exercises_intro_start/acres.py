##printing first question

print("Acre to square feet converter")

##taking user input (acres) and declaring the variable as an integer
acres = input("Enter number of acres: ")
acres = int(acres)
int(acres) * 43560

##calculating acres to square feet using another variable
square_feet = acres * 43560

##printing result
print("Number of square feet: " + str(square_feet))
