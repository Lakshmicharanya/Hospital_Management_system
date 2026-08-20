from database import patients, doctors, appointments, bills

def show_reports():
    print("\n===== REPORTS =====")
    print("Total Patients:", len(patients))
    print("Total Doctors:", len(doctors))
    print("Total Appointments:", len(appointments))
    print("Total Bills Generated:", len(bills))