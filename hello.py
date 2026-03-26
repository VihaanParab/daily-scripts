#Editing user's name by capitalizing/titling and striping the blank/white spaces can all be done together with input or separately
#strip method - editing the user input stored in the variable and removing the whitespaces from the str and also assigning the return value to the variable
#Update By capitalizing user's name two options - either method name.capitalize() / method name.title()
#but if updating user's input separately then name. has to be used and it should be assigned to name whereas for input it can be skipped
name = input("What Is Your Name? ").strip().title()
#split user's name into first and last name i.e 2 variables
first , last = name.split(" ")
# the + operator is useed to print a single BIG argument SPACE is REQUIRED
print("hello, " + name + ".")
# the comma used outside of quotes is used to print MULTIPLE arguments and AUTOMATICALLY have a SPACE
print("hello," , name)
# Inbuilt parameters of positional parameter (PRINT) - sep (separate) and end(it ends with a new line - /n)
print("hello,", end=" ")
print (name)
# Using format function printing Only First Name
print(f"hello, {first}.")