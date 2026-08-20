from patient import add_patient, view_patients, search_patient, delete_patient
from doctors import add_doctor, view_doctors
from appointment import book_appointment, view_appointments
from billing import generate_bill
from reports import show_reports

USERNAME = "chinni"
PASSWORD = "2005"

print("===== HOSPITAL MANAGEMENT SYSTEM =====")

username = input("Enter Username: ")
password = input("Enter Password: ")

if username != USERNAME or password != PASSWORD:
    print("Invalid Login!")
else:
    print("Login Successful!")

    while True:
        print("\n===== MENU =====")
        print("1. Add Patient")
        print("2. View Patients")
        print("3. Search Patient")
        print("4. Delete Patient")
        print("5. Add Doctor")
        print("6. View Doctors")
        print("7. Book Appointment")
        print("8. View Appointments")
        print("9. Generate Bill")
        print("10. Reports")
        print("11. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_patient()

        elif choice == "2":
            view_patients()

        elif choice == "3":
            search_patient()

        elif choice == "4":
            delete_patient()

        elif choice == "5":
            add_doctor()

        elif choice == "6":
            view_doctors()

        elif choice == "7":
            book_appointment()

        elif choice == "8":
            view_appointments()

        elif choice == "9":
            generate_bill()

        elif choice == "10":
            show_reports()

        elif choice == "11":
            print("Thank You!")
            break

        else:
            print("Invalid Choice")