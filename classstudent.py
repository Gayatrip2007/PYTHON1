
class student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll number:", self.roll_no)
        print("Marks:", self.marks)


class studentManagementSystem:
    def __init__(self):
        self.studentList = []

    def add_student(self, name, roll_no, marks):
        s = student(name, roll_no, marks)
        self.studentList.append(s)
        return True

    def display_students(self):
        for s in self.studentList:
            s.display()

    def find_student(self, roll_no):
        for student in self.studentList:
            if student.roll_no == roll_no:
                return student
        return None


def main():
    system = studentManagementSystem()

    system.add_student("so", 1, 34)
    system.add_student("sonal", 2, 354)

    system.display_students()

    result = system.find_student(1)

    if result:
        print("\nStudent Found!")
        result.display()
    else:
        print("Student Not Found!")


if __name__ == "__main__":
    main()


    ADD FIND 
