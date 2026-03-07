name = input("Enter student name: ")
marks1 = int(input("Enter marks in sub1: "))
marks2 = int(input("Enter marks in sub2: "))
marks3 = int(input("Enter marks in sub3: "))
marks4 = int(input("Enter marks in sub4: "))
marks5 = int(input("Enter marks in sub5: "))
total_marks = 500
marks_obtained = marks1+marks2+marks3+marks4+marks5
percentage = (marks_obtained / total_marks)*100
print("total marks = ",total_marks)
print("marks_obtained: ",marks_obtained)
print("percentage: ",percentage)
if percentage >= 40:
    print("Result:pass")
    if percentage >=90:
        print("GRADE - A")
    elif percentage >= 80 and percentage <= 89:
        print("GRADE - B")
    elif percentage >= 70 and percentage <= 79:
        print("GRADE - C")
    elif percentage >= 60 and percentage <= 69:
        print("GRADE - D")
    elif percentage >= 50 and percentage <= 59:
        print("GRADE - E")
    else:
        print("GRADE - F")
        print("you are close to failure")
else:
    print("fail")