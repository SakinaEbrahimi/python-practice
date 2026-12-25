# Class: MyCourses
# This class represents a course that a student is studying.
# It is useful for tracking reading sessions and course completion.

# Attributes:
# title: Stores the course title..
# description: Stores a short course description.
# sessions_read: Stores the number of reading sessions. Starts at 0.
# is_completed: Stores the completion status. Starts as False.

# Methods:
# add_reading_session(session): Adds reading sessions to the total.
# complete_course(): Changes the course status to True.
# uncompleted_course(): Changes the course status to False.

# Numeric rule:
# Reading sessions must be greater than zero.

class MyCourses:
    def __init__(self, title, description):
        self.title = title
        self.description = description
        self.session_read = 0
        self.is_completed = False


    def add_reading_session(self, session):
        if session >= 1:
            self.session_read += session
        else:
            print("Enter session must be greater that zero")

    def complete_course(self):
        self.is_completed = True

    def uncompleted_course(self):
        self.is_completed = False
    

course1 = MyCourses("Python", "My course")
course2 = MyCourses("DataComp", "New course")

course1.add_reading_session(7)
course1.complete_course()
course2.add_reading_session(1)

print("My Courses")
print("Title:",course1.title , "\nDescription:", course1.description,"\nSession read:", course1.session_read, "\nStatus:",course1.is_completed)
print("--------------")
print("Title:", course2.title, "\nDescription:", course2.description, "\nSession read:", course2.session_read,"\nStatus:", course2.is_completed)



# 1. Difference between class and object:
# A class is a blueprint for creating objects.
# An object is an instance of that class with its own data.

# 2. Difference between parameter and self.attribute:
# A parameter receives a value when the object is created.
# self.attribute stores that value inside the object.

# 3. Independent state:
# course1 has 7 reading sessions and completed status True.
# course2 has 1 reading session and completed status False.
# These different values prove that each object maintains
# its own independent state.
