#Mini Student ERP
#login system.
def login():
    username='priyanka'
    password='12345'
    attempts=3

    while(attempts>0):    
            user=input("enter username:")
            passw=input("enter password:")
            if(user==username and passw==password):
                print("Login successfull")
                return True
            else:
                attempts-=1
                print(f"incorrect username or password. attempts left:{attempts}")

                if(attempts==0):
                    print("Too many failed attempts")
                    print("Try again after sometime..!")
                    return False
name=[]
roll_no=[]
marks=[]    
course=[]

#add student.
def add_student():
    r=input("enter roll no:")
    if r ==(r[0] < '0' or r[0] > '9'):
        print("Roll number must have only numbers!")
        return
    if r in roll_no:
         print("This roll number already exists! Please enter a unique roll number.")
         return
    n=input("enter name of student:")
    m=input("enter marks of student:")
    c=input("enter course of student:")
    name.append(n)
    roll_no.append(r)
    marks.append(m)
    course.append(c)


#view student.
def view_student():
    if(len(name)==0):
        print("No record found")
    else:
        print("---Student Records---")
       
        for i in range(len(name)):
            m=int(marks[i])
            if(m>=90):
                g=("Grade A")
            elif(m>=75):
                g=("Grade B")
            elif(m>=50):
                g=("Grade C")
            else:
                g=("FAIL")
        
            print("Name:",name[i],"| Roll no:",roll_no[i],"| Marks:",marks[i],"| Grade:",g,"|Course:",course[i])
            print("-------------------")      


#Search student
def search_student():
    roll=input("enter roll no:")
    if roll in roll_no:
        print("-Student found-")
        index=roll_no.index(roll)
        print("Name:",name[index])
        print("roll no:",roll_no[index])
        print("makrs:",marks[index])
        print("course:",course[index])
    else:
         print("No record found")


#update student info.
def update_info():
    roll=input("enter roll no:")
    if roll in roll_no:
        index=roll_no.index(roll)
        print("---Update Menu---")
        print("1. Update Name")
        print("2. Update Marks")
        print("3. Update Course")
        ch=input("Enter Feild To Update:")

        if(ch=='1'):
            new_name=input("Enter Name:")
            name[index]=new_name
            print("Name Updated Successfully..!")
        elif(ch=='2'):    
            new_marks=input("enter new marks:")
            marks[index]=new_marks
            print("Marks updated successfully")
        elif(ch=='3'):
            new_course=input("enter New Course")
            course[index]=new_course
            print("Course Updated Successfully..!")
    else:
        print("No REcord Found")


#Delete record.
def delete_student():
    roll=input("enter roll no:")
    if roll in roll_no:
        index=roll_no.index(roll)
        del name[index]
        del marks[index]
        del roll_no[index]
        del course[index]
        print("Record Deleted Successfully")
    else:
        print("No Student found")

#Class Averag.
def class_avg():
    if(len(marks)==0):
       print("No Record Found")
    else:
        total=0
        for m in marks:
            total=total+int(m)
        avg=total/len(marks)
        print("Class Average Marks:",avg)


#Total students.
def total_student():
    print("TOtal number of students aree:",len(name))

#clear all records.
def clear_record():
    confirm=input("Are you sure you want to delete all records? (yes/no): ")
    if confirm=='yes' or confirm=='YES':
        name.clear()
        roll_no.clear()
        marks.clear()
        course.clear()
        print("All records deleted successfully.")
    else:
        print("Action cancelled.")

#Main menu.
if login():        
        while True:
            print("=====Student ERP=====")
            print("1. Add student")
            print("2. View student")
            print("3. search student")
            print("4. update Student Info")
            print("5. delete student")
            print("6. Show Class Average")
            print("7. Total students")
            print("8. Clear all Records")
            print("9. Exit")
            
            choice=input("enter your choice (1-6):")

            if(choice=='1'):
                add_student()
            elif(choice=='2'):
                view_student()
            elif(choice=='3'):
                search_student()
            elif(choice=='4'):
                update_info()
            elif(choice=='5'):
                delete_student()
            elif(choice=='6'):
                class_avg()
            elif(choice=='7'):
                total_student()
            elif(choice=='8'):
                clear_record()
            elif(choice=='9'):
                print("Exiting ERP")
                print("Thank You")
                break
            else:
                print("Enter between (1-9)")
               
        
        
        
    
        
    
        
              
