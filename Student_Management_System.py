

student=[]

def add_student():
    name=input("Enter your name: ")
    roll=input("Enter your roll: ")
    pyton=float(input("Enter your pyton mark: "))
    maths=float(input("Enter your math mark: "))
    ai=float(input("Enter your ai mark: "))

    total=pyton+maths+ai
    percent=total/3
    if percent >=75:
         grade="A"
    elif percent >=60:
        grade="B"
    elif percent >=50:
        grade="C"
    elif percent >=35:
        grade="D"
    else:
        grade="F"


    student={
        "name":name,
        "roll":roll,
        "pyton":pyton,
        "maths":maths,
        "ai":ai,
        "grade":grade,
        "percent":percent
    }

    print("Student added successfully")
    print("percent:",percent)
    print("grade:",grade)


    def view_student():
        if not students:
            print("Student not added")
            return
        print("___student list___")
        for student in students:
            print("name:",student["name"])
            print("roll:",student["roll"])
            print("percent:",student["percent"])
            print("grade:",student["grade"])

            print("______________________")


    def search_student():
        roll_no=input("Enter roll no to search: ")
        for student in students:
            if student["roll"] == roll_no:
                print("Student found")
                print("name:",student["name"])
                print("roll:",student["roll"])
                print("percent:",student["percent"])
                print("grade:",student["grade"])
                return
            print("Student not found")

        while True:
            print("\n======student management system======")
            print("1.Add student")
            print("2.View student")
            print("3.Search student")
            print("4.Exit")

            choice=int(input("Enter your choice: "))
            if choice==1:
                add_student()
            elif choice==2:
                view_student()
            elif choice==3:
                search_student()
            elif choice==4:
                print("Thank you ")
                break
            else:
                print("Invalid choice")
add_student()






