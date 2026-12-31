"""
Project       : Pydantic Optional Fields and Default Values
Description   : Demonstrates optional fields and default values
                using Pydantic BaseModel.
Author        : Ram
Created Date  : 31-Dec-2026
Last Updated  : 31-Dec-2026

Demonstration:
- Imports BaseModel from the Pydantic library.
- Defines a Student model inheriting from BaseModel.
- Declares name and age as mandatory fields.
- Declares course as an optional field with None as its default.
- Declares details as an optional field with a default string.
- Creates multiple Student instances with different input values.
- Demonstrates how Pydantic applies default values when
  optional fields are not explicitly provided.
- Displays the created Student model instances.

Note:
Demonstrates optional fields, nullable types and default
values in Pydantic models.
"""

from pydantic import BaseModel

class Student(BaseModel):
    name :  str 
    age : int
    course : str | None = None # here default value is None
    details : str | None = "Details Not Provided"  # here default value is Details Not Provided


student1 = Student(name = 'Ram', age = 20)
student2 = Student(name = 'Ram', age = 20, details = 'NA')
student3 = Student(name = 'Ram', age = 20, course = 'Python', details = 'Python Progrmmaing Language')

print(student1) # name='Ram' age=20 course=None details='Details Not Provided'
print(student2) # name='Ram' age=20 course=None details='NA'
print(student3) # name='Ram' age=20 course='Python' details='Python Progrmmaing Language'

"""
Code Explanation:

1. BaseModel is imported from the Pydantic library.

2. Student inherits from BaseModel, making it a Pydantic model.

3. name: str defines a mandatory string field.

4. age: int defines a mandatory integer field.

5. course: str | None = None defines a field that accepts
   either a string or None, with None as its default value.

6. details: str | None = "Details Not Provided" defines
   a field that accepts either a string or None, with
   "Details Not Provided" as its default value.

7. student1 creates a Student instance without providing
   course and details, so both default values are applied.

8. student2 creates a Student instance with a custom details
   value while course uses its default value.

9. student3 creates a Student instance with explicit values
   for both optional fields.

10. print() displays each Student model instance and its
    corresponding field values.

Note:
Pydantic applies default values when fields are not provided.
The union type str | None allows a field to accept either
a string or None.
"""