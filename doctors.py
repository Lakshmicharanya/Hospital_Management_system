from database import doctors

def add_doctor():
    did = input("Doctor ID: ")
    name = input("Doctor Name: ")
    specialization = input("Specialization: ")

    doctors[did] = {
        "name": name,
        "specialization": specialization
    }

    print("Doctor Added Successfully!")

def view_doctors():
    if len(doctors) == 0:
        print("No Doctors Found")
    else:
        for did, data in doctors.items():
            print(f"\nDoctor ID: {did}")
            print("Name:", data["name"])
            print("Specialization:", data["specialization"])