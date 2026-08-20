from database import patients

def add_patient():
    patient_id = input("Patient ID: ")

    if patient_id in patients:
        print("Patient ID already exists!")
    else:
        name = input("Patient Name: ")
        age = input("Age: ")
        disease = input("Disease: ")
        phn=int(input("Phone number: "))
        patients[patient_id] = {
            "name": name,
            "age": age,
            "disease": disease,
            "phn":phn
        }

        print("Patient Added Successfully!")

def view_patients():
    if len(patients) == 0:
        print("No Patients Found")
    else:
        for pid, data in patients.items():
            print(f"\nPatient ID: {pid}")
            print("Name:", data["name"])
            print("Age:", data["age"])
            print("Disease:", data["disease"])
            print("Phone numberr:",data["phn"])
def search_patient():
    patient_id = input("Enter Patient ID: ")

    if patient_id in patients:
        print("\nPatient Details")
        print("Name:", patients[patient_id]["name"])
        print("Age:", patients[patient_id]["age"])
        print("Disease:", patients[patient_id]["disease"])
        print("Phone number:",patients[patient_id]["phn"])
    else:
        print("Patient Not Found")

def delete_patient():
    patient_id = input("Enter Patient ID: ")

    if patient_id in patients:
        del patients[patient_id]
        print("Patient Deleted Successfully")
    else:
        print("Patient Not Found")