#Laura Ibanez
#File name: Student-App.py
#This program will be able to accept students names and GPAs
#Then determinates if the student qualifies for the Dean's List or the Honor Roll.

while True:
    #Student last name
    last_name = input("Please enter student's last name or ZZZ to quit: ")

    if last_name == "ZZZ":
        print("You quit the program.")
        break

    #Student first name
    first_name = input("Please enter student's first name: ")

    #GPA
    gpa = float(input("Please enter student's GPA: "))
    while gpa < 0.0 or gpa > 4.0:
        print("Invalid GPA. Please enter a valid value (0.0 - 4.0)")
        gpa = float(input("Please enter student's GPA: "))
           
    #Dean's List
    if gpa >= 3.5:
        print(first_name, last_name, "has made the Dean's list.")

    #Honor Roll
    elif gpa >= 3.25:
        print(first_name, last_name, "has made the Honor Roll.")

    else:
        print(first_name, last_name, "does not qualify for honors")
    

