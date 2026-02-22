email=input("enter your email:")
# minimum length check
if(len(email)<6):
    print("invalid email")
# dot must be present 
elif("."  not in email):
    print("invalid email")
# @ check
elif(email.count("@")!=1):
    print("invalid email")
# first character should not be @
elif(email[0]=="@"):
    print("invalid email")
# dot should be after @
else:
    at_index=email.rfind("@")
    dot_index=email.rfind(".")
    if(dot_index<at_index):
        print("invalid email")
# atleast 2 letters after dot 
    elif(len(email)-dot_index<2):
        print("invalid email")
    else:
        print("valid email")



