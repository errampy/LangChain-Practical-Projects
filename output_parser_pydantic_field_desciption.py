"""
Project       : Pydantic Field and Field Metadata
Description   : Demonstrates using Field() to define field
                descriptions and default values in Pydantic.
Author        : Ram
Created Date  : 31-Dec-2026
Last Updated  : 31-Dec-2026

Demonstration:
- Imports BaseModel and Field from the Pydantic library.
- Defines a Student model inheriting from BaseModel.
- Declares name as a mandatory string field.
- Defines age as a mandatory integer field with a description.
- Defines course as an optional field with a default value.
- Adds descriptive metadata to the age and course fields.
- Creates a Student instance with the provided information.
- Displays the created Student model instance.
- Inspects all model field definitions using Student.model_fields.
- Retrieves individual field descriptions from the model metadata.
- Accesses the default value configured for the course field.

Note:
Demonstrates Pydantic Field() usage for field descriptions
and default value configuration.
"""

from pydantic import BaseModel, Field

class Student(BaseModel):
    name : str
    age : int = Field(description='Age of the student')
    course :str | None = Field(
        default='Python',
        description = 'Course details of the student'
        )

student = Student(name='Ram', age=30)
print(student)

print(Student.model_fields)
print(Student.model_fields['age'].description)
print(Student.model_fields['course'].description)
print(Student.model_fields['course'].default)

"""
Code Explanation:

1. BaseModel and Field are imported from the Pydantic library.

2. Student inherits from BaseModel, making it a Pydantic model.

3. name: str defines a mandatory string field.

4. age: int = Field(description='Age of the student')
   defines a mandatory integer field with descriptive metadata.

5. course: str | None defines a field that accepts either
   a string or None.

6. Field(default='Python') assigns Python as the default
   value when the course field is not provided.

7. The description parameter adds descriptive metadata
   to the course field.

8. Student() creates a Pydantic model instance using
   the supplied name and age values.

9. Since course is not provided, Pydantic applies its
   default value of Python.

10. print(student) displays the created Student model
    instance and its field values.
11. Student.model_fields retrieves metadata for all fields
    defined in the Student model.

12. Student.model_fields['age'].description retrieves
    the description configured for the age field.

13. Student.model_fields['course'].description retrieves
    the description configured for the course field.

14. Student.model_fields['course'].default retrieves
    the default value configured for the course field.
    
Note:
Field() provides additional field configuration,
including descriptions, default values and validation constraints.
"""