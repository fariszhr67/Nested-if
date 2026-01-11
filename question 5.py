staff_status = input("Are you a staff?")
access_level = int(input("What are your access level?"))
 
if staff_status == "yes" :
     if access_level >= 5:
         print("Access granted")
     else:
         print("Access denied")
else:
    print("staff only")
 
    