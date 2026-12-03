from doctor import Doctor
from patient import Patient
from appointment import Appointment
from billing import Bill
from admin import Admin
from getpass import getpass


# ==========================================
# DOCTORS
# ==========================================

doctors = [

    Doctor(
        1,
        "Arun Kumar",
        "Cardiologist",
        800
    ),

    Doctor(
        2,
        "Priya",
        "Dermatologist",
        600
    ),

    Doctor(
        3,
        "Rahul",
        "Orthopedic",
        700
    )
]


# ==========================================
# PATIENTS
# ==========================================

patients = []


# ==========================================
# APPOINTMENTS
# ==========================================

appointments = []


# ==========================================
# ADMIN
# ==========================================

admin = Admin("Sri", "0502")


# ==========================================
# DISPLAY DOCTORS
# ==========================================

def display_doctors():

    print("\n========== DOCTORS ==========")

    if not doctors:

        print("No doctors available.")
        return

    for doctor in doctors:

        doctor.display_doctor()


# ==========================================
# DISPLAY PATIENTS
# ==========================================

def display_patients():

    print("\n========== PATIENTS ==========")

    if not patients:

        print("No patients registered.")
        return

    for patient in patients:

        patient.display_patient()


# ==========================================
# ADD DOCTOR
# ==========================================

def add_doctor():

    try:

        doctor_id = int(
            input("Enter Doctor ID: ")
        )

        name = input(
            "Enter Doctor Name: "
        )

        specialization = input(
            "Enter Specialization: "
        )

        fee = float(
            input("Enter Consultation Fee: ₹")
        )

        # Check duplicate ID

        for doctor in doctors:

            if doctor.doctor_id == doctor_id:

                print(
                    "Doctor ID already exists."
                )

                return

        new_doctor = Doctor(
            doctor_id,
            name,
            specialization,
            fee
        )

        doctors.append(new_doctor)

        print(
            "\nDoctor added successfully!"
        )

    except ValueError:

        print(
            "Please enter valid values."
        )


# ==========================================
# UPDATE DOCTOR
# ==========================================

def update_doctor():

    try:

        doctor_id = int(
            input("Enter Doctor ID: ")
        )

        for doctor in doctors:

            if doctor.doctor_id == doctor_id:

                name = input(
                    "Enter New Doctor Name: "
                )

                specialization = input(
                    "Enter New Specialization: "
                )

                fee = float(
                    input("Enter New Fee: ₹")
                )

                doctor.update_doctor(
                    name,
                    specialization,
                    fee
                )

                print(
                    "\nDoctor updated successfully!"
                )

                return

        print("Doctor not found.")

    except ValueError:

        print(
            "Please enter valid values."
        )


# ==========================================
# REGISTER PATIENT
# ==========================================

def register_patient():

    try:

        patient_id = len(patients) + 1

        name = input(
            "Enter Patient Name: "
        )

        age = int(
            input("Enter Age: ")
        )

        gender = input(
            "Enter Gender: "
        )

        phone = input(
            "Enter Phone Number: "
        )

        problem = input(
            "Enter Health Problem: "
        )

        new_patient = Patient(
            patient_id,
            name,
            age,
            gender,
            phone,
            problem
        )

        patients.append(new_patient)

        print("\nPatient registered successfully!")

        print(
            f"Patient ID: {patient_id}"
        )

        return new_patient

    except ValueError:

        print(
            "Please enter valid values."
        )

        return None


# ==========================================
# BOOK APPOINTMENT
# ==========================================

def book_appointment():

    if not patients:

        print(
            "\nNo patients available."
        )

        print(
            "Please register a patient first."
        )

        return

    if not doctors:

        print(
            "\nNo doctors available."
        )

        return

    try:

        patient_id = int(
            input("Enter Patient ID: ")
        )

        doctor_id = int(
            input("Enter Doctor ID: ")
        )

        date = input(
            "Enter Appointment Date: "
        )

        selected_patient = None
        selected_doctor = None

        # Find patient

        for patient in patients:

            if patient.patient_id == patient_id:

                selected_patient = patient
                break

        # Find doctor

        for doctor in doctors:

            if doctor.doctor_id == doctor_id:

                selected_doctor = doctor
                break

        if selected_patient is None:

            print("Patient not found.")
            return

        if selected_doctor is None:

            print("Doctor not found.")
            return

        appointment = Appointment(
            selected_patient,
            selected_doctor,
            date
        )

        appointments.append(
            appointment
        )

        print(
            "\nAppointment booked successfully!"
        )

        appointment.display_appointment()

    except ValueError:

        print(
            "Please enter valid IDs."
        )


# ==========================================
# VIEW APPOINTMENTS
# ==========================================

def view_appointments():

    if not appointments:

        print(
            "\nNo appointments available."
        )

        return

    for appointment in appointments:

        appointment.display_appointment()


# ==========================================
# GENERATE BILL
# ==========================================

def generate_bill():

    if not patients:

        print(
            "\nNo patients available."
        )

        return

    try:

        patient_id = int(
            input("Enter Patient ID: ")
        )

        doctor_id = int(
            input("Enter Doctor ID: ")
        )

        medicine_charge = float(
            input("Enter Medicine Charge: ₹")
        )

        selected_patient = None
        selected_doctor = None

        # Find patient

        for patient in patients:

            if patient.patient_id == patient_id:

                selected_patient = patient
                break

        # Find doctor

        for doctor in doctors:

            if doctor.doctor_id == doctor_id:

                selected_doctor = doctor
                break

        if selected_patient is None:

            print("Patient not found.")
            return

        if selected_doctor is None:

            print("Doctor not found.")
            return

        bill = Bill(
            selected_patient,
            selected_doctor,
            medicine_charge
        )

        bill.generate_bill()

    except ValueError:

        print(
            "Please enter valid values."
        )


# ==========================================
# ADMIN MENU
# ==========================================

def admin_menu():

    while True:

        admin.display_menu()

        choice = input(
            "Enter your choice: "
        )

        if choice == "1":

            display_doctors()

        elif choice == "2":

            add_doctor()

        elif choice == "3":

            update_doctor()

        elif choice == "4":

            display_patients()

        elif choice == "5":

            print(
                "\nAdmin logged out successfully."
            )

            break

        else:

            print(
                "\nInvalid choice."
            )


# ==========================================
# PATIENT MENU
# ==========================================

def patient_menu():

    while True:

        print("\n========== PATIENT MENU ==========")

        print("1. Register Patient")
        print("2. View Doctors")
        print("3. Book Appointment")
        print("4. View Appointments")
        print("5. Generate Bill")
        print("6. Exit")

        choice = input(
            "Enter your choice: "
        )

        if choice == "1":

            register_patient()

        elif choice == "2":

            display_doctors()

        elif choice == "3":

            book_appointment()

        elif choice == "4":

            view_appointments()

        elif choice == "5":

            generate_bill()

        elif choice == "6":

            print(
                "\nThank you!"
            )

            break

        else:

            print(
                "\nInvalid choice."
            )


# ==========================================
# MAIN PROGRAM
# ==========================================

print("=" * 45)
print("       HOSPITAL MANAGEMENT SYSTEM")
print("=" * 45)


while True:

    print("\n========== MAIN MENU ==========")

    print("1. Admin Login")
    print("2. Patient")
    print("3. Exit")

    choice = input(
        "Enter your choice: "
    )

    # ======================================
    # ADMIN LOGIN
    # ======================================

    if choice == "1":

        print(
            "\n========== ADMIN LOGIN =========="
        )

        username = input(
            "Enter Username: "
        )

        password = getpass(
            "Enter Password: "
        )

        if admin.login(
            username,
            password
        ):

            print(
                "\nLogin successful!"
            )

            admin_menu()

        else:

            print(
                "\nInvalid username or password."
            )

    # ======================================
    # PATIENT
    # ======================================

    elif choice == "2":

        patient_menu()

    # ======================================
    # EXIT
    # ======================================

    elif choice == "3":

        print(
            "\nThank you for using"
        )

        print(
            "Hospital Management System!"
        )

        break

    else:

        print(
            "\nInvalid choice."
        )