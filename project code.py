import os

# File name
FILE_NAME = "patients.txt"

# Add patient
def add_patient():
    with open(FILE_NAME, "a") as f:
        pid = input("Enter Patient ID: ")
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        gender = input("Enter Gender: ")
        disease = input("Enter Disease: ")

        record = pid + "," + name + "," + age + "," + gender + "," + disease + "\n"
        f.write(record)

    print("Patient record added successfully!\n")


# View all patients
def view_patients():
    if not os.path.exists(FILE_NAME):
        print("No records found\n")
        return

    with open(FILE_NAME, "r") as f:
        print("\n--- Patient Records ---")
        for line in f:
            pid, name, age, gender, disease = line.strip().split(",")
            print(f"ID:{pid} | Name:{name} | Age:{age} | Gender:{gender} | Disease:{disease}")
    print()


# Search patient
def search_patient():
    pid_search = input("Enter Patient ID to search: ")
    found = False

    with open(FILE_NAME, "r") as f:
        for line in f:
            pid, name, age, gender, disease = line.strip().split(",")
            if pid == pid_search:
                print("\nPatient Found:")
                print(f"Name:{name}, Age:{age}, Gender:{gender}, Disease:{disease}\n")
                found = True

    if not found:
        print("Patient not found\n")


# Update patient
def update_patient():
    pid_search = input("Enter Patient ID to update: ")
    updated_records = []
    found = False

    with open(FILE_NAME, "r") as f:
        for line in f:
            pid, name, age, gender, disease = line.strip().split(",")

            if pid == pid_search:
                print("Enter new details")
                name = input("Name: ")
                age = input("Age: ")
                gender = input("Gender: ")
                disease = input("Disease: ")
                found = True

            updated_records.append(f"{pid},{name},{age},{gender},{disease}\n")

    with open(FILE_NAME, "w") as f:
        f.writelines(updated_records)

    if found:
        print("Record updated successfully\n")
    else:
        print("Patient not found\n")


# Delete patient
def delete_patient():
    pid_search = input("Enter Patient ID to delete: ")
    updated_records = []
    found = False

    with open(FILE_NAME, "r") as f:
        for line in f:
            pid, name, age, gender, disease = line.strip().split(",")

            if pid != pid_search:
                updated_records.append(line)
            else:
                found = True

    with open(FILE_NAME, "w") as f:
        f.writelines(updated_records)

    if found:
        print("Record deleted successfully\n")
    else:
        print("Patient not found\n")


# Main menu
while True:
    print("---- Hospital Patient Record System ----")
    print("1. Add Patient")
    print("2. View Patients")
    print("3. Search Patient")
    print("4. Update Patient")
    print("5. Delete Patient")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_patient()
    elif choice == "2":
        view_patients()
    elif choice == "3":
        search_patient()
    elif choice == "4":
        update_patient()
    elif choice == "5":
        delete_patient()
    elif choice == "6":
        print("Exiting program...")
        break
    else:
        print("Invalid choice\n")