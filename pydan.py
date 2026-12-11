
from pydantic import BaseModel
from typing import Optional


class Student(BaseModel):
    name: str
    age: int
    marks: float
    married: Optional[bool] = True
    allergies: Optional[list[str]] = None
    cont_info: Optional[dict[str, str]] = None


# Creating Student object
student = Student(
    name="Krish",
    age="20",
    marks=95,
    # married=False,
    # allergies=["dust", "pollen"],
    # cont_info={
    #     "email": "krish@gmail.com",
    #     "phone": "1234567890"
    # }
)

# Printing complete object
print("Student Details:")
print(student)

# Accessing individual attributes
print("\nIndividual Details:")
print("Name:", student.name)
print("Age:", student.age)
print("Marks:", student.marks)
print("Married:", student.married)
print("Allergies:", student.allergies)
print("Contact Information:", student.cont_info)

# Checking data types
print("\nData Types:")
print(type(student.name))
print(type(student.age))
print(type(student.marks))
print(type(student.married))
print(type(student.allergies))
print(type(student.cont_info))

# Converting Pydantic model into dictionary
print("\nDictionary:")
print(student.model_dump())

# Converting Pydantic model into JSON
print("\nJSON:")
print(student.model_dump_json(indent=4))