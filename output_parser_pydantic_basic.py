"""
Project       : Basic Pydantic BaseModel
Description   : Demonstrates creating a Pydantic model with
                typed fields and validating student information.
Author        : Ram
Created Date  : 30-Dec-2026
Last Updated  : 30-Dec-2026

Demonstration:
- Imports BaseModel from the Pydantic library.
- Creates a Student class inheriting from BaseModel.
- Defines name, age and course fields with their data types.
- Creates a Student model instance with sample data.
- Validates the supplied data against the declared field types.
- Displays the Student model object's type.
- Accesses and displays individual student attributes.

Note:
Demonstrates basic Pydantic model creation and data validation.
"""

from pydantic import BaseModel

class Student(BaseModel):
    name:str
    age:int
    course:str

student = Student(name='Ram', age=25, course='Langchain')
print(type(student))
print(student.name)
print(student.age)
print(student.course)

"""
Code Explanation:

1. BaseModel is imported from the Pydantic library.

2. The Student class inherits from BaseModel, making it
   a Pydantic model.

3. name: str defines the name field with a string type.

4. age: int defines the age field with an integer type.

5. course: str defines the course field with a string type.

6. Student() creates a Pydantic model instance using
   the supplied student information.

7. Pydantic validates the supplied data against the
   declared field types during model creation.

8. type(student) identifies the created object's type.

9. student.name accesses the student's name.

10. student.age accesses the student's age.

11. student.course accesses the student's course.

Note:
Pydantic BaseModel provides structured data validation
and model representation using Python type annotations.
"""