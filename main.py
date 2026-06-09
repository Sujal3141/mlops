import numpy as np
import pandas as pd   

students ={'name' :["Sujal","Naresh","Shubham","Shahil","Shivam"],
           'Marks':[90,80,70,60,50]}
students = pd.DataFrame(students)
students.to_csv("students.csv",index=False)