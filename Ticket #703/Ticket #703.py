from collections import defaultdict
students = defaultdict(dict)
students[1000]["Name"] = "amro"
students[1000]["grade"] = [100.0, 90.0, 80.0]

print(students[1000])