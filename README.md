# 🏥 Hospital Management System Using Python OOP

A console-based **Hospital Management System** developed using **Python and Object-Oriented Programming (OOP)** principles. The system provides separate functionalities for administrators and patients, including doctor management, patient registration, appointment booking, and bill generation.

## 📌 Features

### 👨‍💼 Admin

* Secure admin login
* View available doctors
* Add new doctors
* Update doctor details
* View registered patients
* Logout functionality

### 🧑‍⚕️ Doctor Management

* Store doctor ID, name, specialization, and consultation fee
* Display doctor information
* Update doctor details

### 🧑‍🤝‍🧑 Patient Management

* Register new patients
* Store patient ID, name, age, gender, phone number, and health problem
* Display patient information

### 📅 Appointment Management

* Book appointments between patients and doctors
* Automatically generate appointment IDs
* Store patient, doctor, specialization, and appointment date
* View booked appointments

### 💳 Billing System

* Generate hospital bills
* Calculate consultation fee and medicine charges
* Automatically calculate total amount
* Generate a unique bill ID

## 🛠️ Technologies Used

* **Python**
* **Object-Oriented Programming (OOP)**
* Python Classes & Objects
* Lists
* Functions
* Exception Handling
* `getpass` Module

## 📂 Project Structure

```text
Hospital-Management-System-Using-Python-OOPs/
│
├── main.py
├── admin.py
├── doctor.py
├── patient.py
├── appointment.py
├── billing.py
└── README.md
```

## 🧩 OOP Concepts Used

This project demonstrates core Python OOP concepts through separate classes:

* **Admin** – Handles authentication and admin menu operations
* **Doctor** – Manages doctor information and updates
* **Patient** – Manages patient information
* **Appointment** – Creates and manages appointment details
* **Bill** – Calculates consultation and medicine charges

The project uses classes and objects to organize the different hospital management operations.

## ⚙️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/M-Nagaraj02/Hospital-Management-System-Using-Python-OOPs.git
```

### 2. Navigate to the project directory

```bash
cd Hospital-Management-System-Using-Python-OOPs
```

### 3. Run the main program

```bash
python main.py
```

## 🔐 Admin Login

The project includes an admin authentication system using username and password verification.

> **Note:** This is a learning project, so the current implementation uses credentials defined directly in the source code.

## 🖥️ Main Menu

```text
========== MAIN MENU ==========
1. Admin Login
2. Patient
3. Exit
```

### Patient Menu

```text
========== PATIENT MENU ==========
1. Register Patient
2. View Doctors
3. Book Appointment
4. View Appointments
5. Generate Bill
6. Exit
```

The patient workflow supports registration, doctor viewing, appointment booking, appointment viewing, and bill generation.

## 💰 Billing

The billing module calculates the total amount using:

```text
Total Amount = Consultation Fee + Medicine Charge
```

The consultation fee is retrieved from the selected doctor and combined with the medicine charge to generate the final bill.

## 🎯 Project Objective

The main objective of this project is to demonstrate how **Python Object-Oriented Programming** can be applied to build a simple real-world **Hospital Management System** with modular classes and menu-driven operations.

## 🚀 Future Enhancements

* Database integration using MySQL or SQLite
* GUI using Tkinter
* Password hashing and improved authentication
* Prescription management
* Patient medical history
* Appointment cancellation and rescheduling
* Persistent data storage
* Search and filtering functionality

## 👨‍💻 Author

**Nivetha B**

GitHub: https://github.com/nivetha228
