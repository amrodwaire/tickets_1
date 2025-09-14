import os
try:
        if not os.path.exists("graed.txt"):
         print("error1")
        with open("graed.txt","r") as file:
            grades = file.read()
except FileNotFoundError:
            print("error2")
except Exception as e:
        print("error3")