class Doctor:

    def __init__(self, doctor_id, name, specialization, fee):
        self.doctor_id = doctor_id
        self.name = name
        self.specialization = specialization
        self.fee = fee

    def display_doctor(self):

        print(f"Doctor ID       : {self.doctor_id}")
        print(f"Doctor Name     : {self.name}")
        print(f"Specialization  : {self.specialization}")
        print(f"Consultation Fee: ₹{self.fee}")
        print("-" * 40)

    def update_doctor(self, name, specialization, fee):

        self.name = name
        self.specialization = specialization
        self.fee = fee