class Appointment:

    appointment_count = 1000

    def __init__(self, patient, doctor, date):

        Appointment.appointment_count += 1

        self.appointment_id = Appointment.appointment_count
        self.patient = patient
        self.doctor = doctor
        self.date = date

    def display_appointment(self):

        print("\n========== APPOINTMENT ==========")
        print(f"Appointment ID : {self.appointment_id}")
        print(f"Patient        : {self.patient.name}")
        print(f"Doctor         : Dr. {self.doctor.name}")
        print(f"Specialization : {self.doctor.specialization}")
        print(f"Date           : {self.date}")
        print("=================================")
        