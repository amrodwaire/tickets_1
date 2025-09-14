class Student:
    def __init__(self,name:str,id:int,grades:list[float]) -> None:
       self.name = name
       self.id = id
       self.grades = grades
    def cal_gpa(self):
        return (sum(self.grades)/len(self.grades)*0.04)
Student=Student('A',1,[40,100,100])
print(Student.cal_gpa())