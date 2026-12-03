class Patient:

    def __init__(self, patient_id, name, age, gender, phone, problem):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.phone = phone
        self.problem = problem

    def display_patient(self):

        print(f"Patient ID : {self.patient_id}")
        print(f"Name       : {self.name}")
        print(f"Age        : {self.age}")
        print(f"Gender     : {self.gender}")
        print(f"Phone      : {self.phone}")
        print(f"Problem    : {self.problem}")
        print("-" * 40)

        