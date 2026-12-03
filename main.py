import numpy as np
data_type = [('name', 'S15'), ('class', int), ('height',float)]
student_details = [('Chethan', 5 , 4.69), ('Banana', 5, 4.8), ('Dhanush', 5, 5.1)]
students = np.array(student_details, dtype=data_type)
print("Original array:")
print(students)
print("Sort by height:")
print(np.sort(students, order='height'))