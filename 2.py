               #Student Eligibility system!

marks=int(input("Enter Total Marks"))
att=int(input("Enter Total Attendence"))
quiz=int(input("Enter Total Quiz"))
assignment=int(input("Enter Assignment Marks"))
mid=int(input("Enter Total Mid Marks"))
final=int(input("Enter Total Final Marks"))

if marks>= 80 and att>=85 and quiz>=7 and assignment>=7 and mid>=25 and final>=45:
    print("Eligible For 100% Scholorship")
    
elif marks>= 80 and att>=80 and quiz>=6 and assignment>=6 and mid>=25 and final>=45:
    print("Eligible For 100% Scholorship")
    
elif marks>= 70 and att>=70 and quiz>=5 and assignment>=5 and mid>=20 and final>=40:
    print("Eligible For 100% Scholorship")
   
elif marks>= 60 and att>=60 and quiz>=4 and assignment>=4 and mid>=18 and final>=35:
    print("Eligible For 100% Scholorship")   
   
elif marks>= 50 and att>=50 and quiz>=3 and assignment>=3 and mid>=15 and final>=30:
    print("Eligible For 100% Scholorship")
    
else: print("Not Allowes To Sit In Exams")
