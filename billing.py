class Bill:

    bill_count = 5000

    def __init__(self, patient, doctor, medicine_charge=0):

        Bill.bill_count += 1

        self.bill_id = Bill.bill_count
        self.patient = patient
        self.doctor = doctor
        self.medicine_charge = medicine_charge

    def generate_bill(self):

        consultation_fee = self.doctor.fee

        total = consultation_fee + self.medicine_charge

        print("\n================================")
        print("          HOSPITAL BILL")
        print("================================")

        print(f"Bill ID          : {self.bill_id}")
        print(f"Patient          : {self.patient.name}")
        print(f"Doctor           : Dr. {self.doctor.name}")
        print(f"Consultation Fee : ₹{consultation_fee}")
        print(f"Medicine Charge  : ₹{self.medicine_charge}")

        print("--------------------------------")
        print(f"TOTAL AMOUNT     : ₹{total}")
        print("================================")
        print("       Thank You!")
        print("================================")