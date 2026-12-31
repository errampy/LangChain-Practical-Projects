"""
Project       : Pydantic Validation Exception Handling
Description   : Demonstrates handling missing mandatory fields
                using Pydantic ValidationError.
Author        : Ram
Created Date  : 31-Dec-2026
Last Updated  : 31-Dec-2026

Demonstration:
- Imports BaseModel and ValidationError from Pydantic.
- Defines a Student model with mandatory fields.
- Attempts to create a Student instance without the course field.
- Pydantic validates the supplied data during model creation.
- Raises ValidationError when the mandatory course field is missing.
- Catches the exception using a try-except block.
- Displays the human-readable validation error using print(e).
- Displays structured validation details using e.errors().

Note:
Demonstrates Pydantic validation exception handling
and inspection of structured error information.
"""

from pydantic import BaseModel, ValidationError

class Student(BaseModel):
    '''
    Here all fields are mandatory
    '''
    name : str
    age : int
    course : str

try:
    student = Student(name='Ram', age=20)
    print(student)

except ValidationError as e:
    print('Exception: ',e)
    print('Error',e.errors())

"""
Code Explanation:

1. BaseModel is imported to create a Pydantic data model.

2. ValidationError is imported to handle Pydantic
   validation exceptions.

3. Student inherits from BaseModel, making it a Pydantic model.

4. name: str defines a mandatory string field.

5. age: int defines a mandatory integer field.

6. course: str defines a mandatory string field.

7. The try block attempts to create a Student instance
   without providing the required course field.

8. Pydantic validates the supplied data during model creation.

9. Since course is missing, Pydantic raises ValidationError.

10. The except block catches the ValidationError exception.

11. print(e) displays the human-readable validation error.

12. e.errors() returns structured validation error details
    as a list of dictionaries.

Note:
ValidationError allows applications to handle invalid
or incomplete input without terminating unexpectedly.
"""