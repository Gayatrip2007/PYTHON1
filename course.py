class course_info:
    college_name = "Saraswati"

    def __init__(self, course_name, number):
        self.course_name = course_name
        self.number = number

    def showInfo(self):
        print(f"My course is {self.course_name} of duration {self.number} years at {self.college_name}")


c = course_info("Computer Engineering", 4)
c1 = course_info("AIML", 4)
c.showInfo()
c1.showInfo()

