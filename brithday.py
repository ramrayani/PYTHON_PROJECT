#from datetime import datetime
 #calclate the days  of the person being based on his birth date ;
 # user will enter his birth date in the format of dd-mm-yyyy;
 #age  =today date - birth day
 #no of days= age*365


from datetime import datetime

# Function to handle string input and convert to a date object
#from datetime import datetime

birthdate_str = input("Enter your birthdate (YYYY-MM-DD): ")
birthdate = datetime.strptime(birthdate_str, "%Y-%m-%d")
today = datetime.today()

days_since_birth = (today - birthdate).days
print("Days since birth:", days_since_birth)


 
