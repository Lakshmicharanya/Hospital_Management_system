from database import patients, doctors, appointments

def book_appointment():
    patient_id = input("Patient ID: ")
    did = input("Doctor ID: ")
    date = input("Appointment Date: ")

    if patient_id in patients and did in doctors:
        appointments.append({
            "patient_id": patient_id,
            "doctor_id": did,
            "date": date
        })

        print("Appointment Booked Successfully!")
    else:
        print("Invalid Patient ID or Doctor ID")

def view_appointments():
    if len(appointments) == 0:
        print("No Appointments Found")
    else:
        for appointment in appointments:
            print("\nPatient ID:", appointment["patient_id"])
            print("Doctor ID:", appointment["doctor_id"])
            print("Date:", appointment["date"])