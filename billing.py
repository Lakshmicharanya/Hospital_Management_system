from database import patients, bills

def generate_bill():
    patient_id = input("Patient ID: ")

    if patient_id in patients:
        consultation_fee = float(input("Consultation Fee: "))
        medicine_fee = float(input("Medicine Fee: "))

        total = consultation_fee + medicine_fee
        bills[patient_id] = total

        print("Total Bill:", total)
    else:
        print("Patient Not Found")