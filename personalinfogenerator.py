given="NAME:John Smith|AGE:22|COURSE:BSc CSIT|COLLEGE:ABC College"
name=given[0:15:1]
age=given[16:22:1]
course=given[23:38:1]
college=given[-19:]
name=name.upper()
course=course.lower()
print(f'{name}')
print(f'{age}')
print(f'{course}') 
print(f'{college}')
 