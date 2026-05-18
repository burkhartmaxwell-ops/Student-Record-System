# Name: Max Burkhart
# Date: May 17, 2026
# Assignment: Student Record Management System

class Student:
    # represents student record

    def __init__(self, first_name, last_name, student_id, email, major, gpa, credits_completed, enrollment_status):
        self.first_name = first_name
        self.last_name = last_name
        self.student_id = student_id
        self.email = email
        self.major = major

        # GPA
        if 0.0 <= gpa <= 4.0:
            self.gpa = gpa 
        else:
            print("Error: GPA must be between 0.0 and 4.0")
            self.gpa = 0.0

        #Credit
        if credits_completed >= 0:
            self.credits_completed = credits_completed
        else:
            print("Error: Credits cannot be negative")
            self.credits_completed = 0 

        self.enrollment_status = enrollment_status

    def get_full_name(self):
        # returns students full name
        return f"{self.first_name} {self.last_name}"

    def update_gpa(self, new_gpa):
        # updates if gpa is valid
        if 0.0 <= new_gpa <= 4.0:
            self.gpa = new_gpa
            print(f"{self.get_full_name()}'s GPA updated to {self.gpa}")
        else:
            print("Error: GPA must be between 0.0 and 4.0")

    def add_credits(self, credits):
            # adds credits if positive
            if credits > 0:
                self.credits_completed += credits
                print(f"{credits} credits added to {self.get_full_name()}")
            else:
                print("Error: Credits must be positive")

    def get_class_standing(self):
            # returns class standing based on credits
            if self.credits_completed <= 29:
                return "Freshman"
            elif self.credits_completed <= 59:
                return "Sophomore"
            elif self.credits_completed <= 89:
                return "Junior"
            else:
                return "Senior"
        
    def is_on_deans_list(self):
            # True if GPA is 3.5 or higher
            return self.gpa >= 3.5
        
    def display_info(self):

        deans_list = "Yes" if self.is_on_deans_list() else "No"

        print(f"Student: {self.get_full_name()} ({self.student_id})")
        print(f"Email: {self.email}")
        print(f"Major: {self.major}")
        print(f"GPA: {self.gpa}")
        print(f"Credits: {self.credits_completed}")
        print(f"Status: {self.enrollment_status}")
        print(f"Class Standing: {self.get_class_standing()}")
        print(f"Dean's List: {deans_list}")
        print()

class Course:
    # represents course offering

    def __init__(self, course_code, course_name, credits, instructor, max_capacity):
        
        self.course_code = course_code
        self.course_name = course_name
        self.credits = credits
        self.instructor = instructor
        self.max_capacity = max_capacity
        self.enrolled_students = []
    
    def enroll_student(self, student):
        # enrolls student if allowed

        if not self.is_full():
            self.enrolled_students.append(student)
            print(f"Successfully enrolled "
                  f"{student.get_full_name()} in {self.course_code}")
            
        else:
            print(f"Course is full. Cannot enroll "
                  f"{student.get_full_name()} in {self.course_code}")
        
    def drop_student(self, student_id):
            # drops student using ID

            for student in self.enrolled_students:
                if student.student_id == student_id:
                    self.enrolled_students.remove(student)
                    print(f"{student.get_full_name()} has been dropped "
                          f"from {self.course_code}")
                    return
                

            print(f"Student with ID {student_id} not found.")

    def get_enrollment_count(self):
        # returns number of enrolled students
        return len(self.enrolled_students)

    def is_full(self):
        # returns true if at max capacity
        return self.get_enrollment_count() >= self.max_capacity

    def get_roster(self):
        # returns list of full student names
        roster = []

        for student in self.enrolled_students:
            roster.append(student.get_full_name())

        return roster

    def display_course_info(self):
        # displays formatted course code

        status = "FULL" if self.is_full() else "OPEN"

        print(f"Course: {self.course_code} - {self.course_name}")
        print(f"Instructor: {self.instructor}")
        print(f"Credits: {self.credits}")
        print(f"Enrollment: "
              f"{self.get_enrollment_count()}/{self.max_capacity}")
        print(f"Status: {status}")
        print()

        print("Enrolled Students:")

        if len(self.enrolled_students) == 0:
            print("  No students enrolled.")
        else:
            count = 1
            for student in self.enrolled_students:
                print(f"  {count}. {student.get_full_name()}")
                count += 1

        print()


# MAIN PROGRAM

print("===================================")
print("STUDENT RECORD MANAGEMENT SYSTEM")
print("===================================")
print()

# CREATING STUDENTS

print("--- Creating Students ---")

student1 = Student(
    "John", "Smith", "STU001",
    "jsmith@ocu.edu", "Computer Science",
    3.8, 95, "Full-Time"
)

student2 = Student(
    "Sarah", "Johnson", "STU002",
    "sjohnson@ocu.edu", "Information Technology",
    3.6, 75, "Full-Time"
)

student3 = Student(
    "Michael", "Davis", "STU003",
    "mdavis@ocu.edu", "Computer Science",
    3.2, 45, "Full-Time"
)

student4 = Student(
    "Emily", "Wilson", "STU004",
    "ewilson@ocu.edu", "Data Science",
    3.9, 110, "Full-Time"
)

student5 = Student(
    "James", "Brown", "STU005",
    "jbrown@ocu.edu", "Computer Science",
    3.3, 25, "Part-Time" 
)

students = [student1, student2, student3, student4, student5]

for student in students:
    print(f"Student created: "
          f"{student.get_full_name()} ({student.student_id})")

print()

# CREATING COURSES

print("--- Creating Courses ---")

course1 = Course(
    "CS125",
    "Programming for Everyone II",
    3,
    "Dr. Miller",
    4
)

course2 = Course(
    "DS200",
    "Introduction to Data Science",
    3,
    "Dr. Thompson",
    3
)

print(f"Course created: "
      f"{course2.course_code} - {course2.course_name}")

print()

#ENROLLING STUDENTS

print("--- Enrolling Students ---")

course1.enroll_student(student1)
course1.enroll_student(student2)
course1.enroll_student(student3)
course1.enroll_student(student4)
course1.enroll_student(student5)

print()

# TESTING METHODS

print("--- Testing Credit Updates ---")

student5.add_credits(10)
student2.add_credits(-5)   # Invalid Credits

print()

print("--- Testing Drop Student ---")

course1.drop_student("STU003")

print()

# Re-Enroll after drop
course1.enroll_student(student5)

print()

# Display Student Info

print("--- Student Information ---")

course1.display_course_info()
course2.display_course_info()

# deans list report

print ("--- Dean's List Students ---")
print("Dean's List (GPA >= 3.5):")

for student in students:
    if student.is_on_deans_list():
        print(f" -{student.get_full_name()} "
              f"({student.gpa} GPA)")
        
print()

print("===================================")
print("END OF REPORT")
print("===================================")