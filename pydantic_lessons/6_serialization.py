from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pin: str

class Patient(BaseModel):
    name: str
    gender: str
    age: int
    address: Address
    married: bool = False

address_dict = {'city': 'gurgaon', 'state': 'haryana', 'pin': '122001'}

address1 = Address(**address_dict)

patient_dict = {'name': 'Ronak', 'gender': 'male', 'age': 35, 'address': address1}

patient1 = Patient(**patient_dict)

temp1 = patient1.model_dump(include=['name'])
print(temp1)

temp2 = patient1.model_dump(exclude=['name'])
print(temp2)

temp3 = patient1.model_dump(exclude_unset=True)
print(temp3)

temp4 = patient1.model_dump(exclude={'name': True, 'address': {'state'}})
print(temp4)























