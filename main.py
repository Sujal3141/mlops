import numpy as np
import pandas as pd   

students ={'name' :["Sujal","Naresh","Shubham","Shahil","Shivam"],
           'Marks':[90,80,70,60,50]}

students = pd.DataFrame(students)
students['Marks']=students['Marks'].apply(lambda x: x/10)
students.to_csv("data/students.csv",index=False)