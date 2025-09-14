class Student():
    def __init__(self,grades:list[float]):
        self.grades=grades
    def gpa_cal(self,grades):
        return sum(self.grades)/len(self.grades)*0.04
student=Student(grades=[40,100,100])
print(student.gpa_cal(student.grades))

