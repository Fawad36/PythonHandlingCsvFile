
#!......................................Write A python Porgram To write data into Csv File 

#*....  Example 1  .....
# import csv
# with open('employe.csv','w,newline=') as file:
#     writer = csv.writer(file)
#     writer.writerow(['name','age','city'])
#     writer.writerow(['fawad',24,'karachi'])
#     writer.writerow(['jawad',25,'lahore'])
#     writer.writerow(['waqas',26,'islamabad'])
#     writer.writerow(['talha',27,'peshawar'])
#     print('data written successfully')



#*....  Example 2  .....
import csv
with open('employe.csv','w',newline='') as f:
    w = csv.writer(f) # returns csv writer object
    w.writerow(['Emp_Name','Emp_Age','Emp_city','Emp_Salary'])
    n=int(input('Enter number of employe you want to add: '))
    for i in range(n):
        name = input('Enter employe name: ')
        age = int(input('Enter Empolye Age: '))
        city = input('Enter empolye City: ')
        salary = float(input('Enter Employe Salary: '))
        w.writerow([name,age,city,salary])
print('Total employe added successfully') 

    