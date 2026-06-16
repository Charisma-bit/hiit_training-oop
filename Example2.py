""""

Write a python program that tells a user their grade in a particular course:

Collect the course code from the user
Collect the score
Display the course code, score and the grade, i.e CSC 101 - 65 - B
A:70-100, B:60-69, C:50-59, D:45-49, E:40-44, F:0-39
"""

course_code = input("Enter The Course Code: ")
score_str = input("Enter Your Score: ")

if score_str.isdigit():
    score = int(score_str)
    
if score >= 70 and score <=100:
    print(f"{course_code} - {score} - A")
elif score >= 60 and score <= 69:
    print(f"{course_code} - {score} B")
elif score >= 50 and score <= 50:
    print(f"{course_code} - {score} - C")
elif score >= 45 and score <= 49:
    print(f"{course_code} {score} D")
elif score >= 40 and score <= 44:
    print(f"{course_code} - {score} E")
elif score >= 0 and score <=39:
    print(f"{course_code} {score} - F")
     
else:
    print("The score must be a nunber.........")
