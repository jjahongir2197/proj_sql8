# Departments
d1 = Department(name='IT')
d2 = Department(name='Marketing')
d3 = Department(name='Finance')
d4 = Department(name='HR')
d5 = Department(name='Sales')

db.session.add_all([d1, d2, d3, d4, d5])
db.session.commit()


# Employees
e1 = Employee(firstname='Azamat', lastname='Tohirov', department_id=1)
e2 = Employee(firstname='Dilshod', lastname='Karimov', department_id=2)
e3 = Employee(firstname='Malika', lastname='Xasanova', department_id=3)
e4 = Employee(firstname='Jasur', lastname='Aliyev', department_id=1)
e5 = Employee(firstname='Nodira', lastname='Rahimova', department_id=4)

db.session.add_all([e1, e2, e3, e4, e5])
db.session.commit()


# Projects
p1 = Project(title='CRM System', employee_id=1)
p2 = Project(title='Ad Campaign', employee_id=2)
p3 = Project(title='Budget Plan', employee_id=3)

db.session.add_all([p1, p2, p3])
db.session.commit()


# Tasks
t1 = Task(name='Backend yozish', project_id=1)
t2 = Task(name='Frontend qilish', project_id=1)
t3 = Task(name='Reklama dizayni', project_id=2)

db.session.add_all([t1, t2, t3])
db.session.commit()


# EmployeeTasks
et1 = EmployeeTask(employee_id=1, task_id=1)
et2 = EmployeeTask(employee_id=1, task_id=2)
et3 = EmployeeTask(employee_id=2, task_id=3)

db.session.add_all([et1, et2, et3])
db.session.commit()
