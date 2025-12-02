# Hospital Patient Management System (Using Pandas + NumPy only)
# Name: Siddhi Dagar
# Roll No: 2501060046
# Course: BCA (AI & DS)
# Semester: 1st
# Assignment: Unit-3

import pandas as pd
import numpy as np


# ----------------------------------------------------
# DataFrames for Patients, Doctors, Assignments
# ----------------------------------------------------
patients_df = pd.DataFrame(columns=["patient_id", "name", "age", "disease", "status"])
doctors_df = pd.DataFrame(columns=["doctor_id", "name", "specialization"])
assignments_df = pd.DataFrame(columns=["patient_id", "doctor_id"])


# ----------------------------------------------------
# Helper Functions
# ----------------------------------------------------
def get_nonempty(prompt):
    """Get non-empty user input"""
    while True:
        v = input(prompt).strip()
        if v:
            return v
        print("Input cannot be empty.")


# ----------------------------------------------------
# Patient Management
# ----------------------------------------------------
def add_patient():
    global patients_df

    pid = get_nonempty("Patient ID: ")
    if pid in patients_df["patient_id"].values:
        print("Patient ID already exists.")
        return

    name = get_nonempty("Name: ")
    age = int(get_nonempty("Age: "))
    disease = get_nonempty("Disease: ")

    new_row = pd.DataFrame([[pid, name, age, disease, "Admitted"]],
                           columns=patients_df.columns)

    patients_df = pd.concat([patients_df, new_row], ignore_index=True)
    print("Patient added successfully.")


def search_patient():
    pid = get_nonempty("Enter Patient ID: ")
    result = patients_df[patients_df["patient_id"] == pid]

    print(result if not result.empty else "Patient not found.")


def display_patients():
    if patients_df.empty:
        print("No patients available.")
        return

    print("\n--- Patients List ---")

    for i, row in patients_df.iterrows():
        assigned = assignments_df[assignments_df["patient_id"] == row["patient_id"]]

        doctor = assigned["doctor_id"].values[0] if not assigned.empty else "None"
        print(f"{row['patient_id']} | {row['name']} | Age: {row['age']} | "
              f"{row['disease']} | {row['status']} | Doctor: {doctor}")


def discharge_patient():
    global patients_df, assignments_df

    pid = get_nonempty("Patient ID: ")
    if pid not in patients_df["patient_id"].values:
        print("Patient not found.")
        return

    # Update status using NumPy-style indexing
    idx = np.where(patients_df["patient_id"].values == pid)[0][0]
    patients_df.at[idx, "status"] = "Discharged"

    # remove doctor assignment
    assignments_df.drop(assignments_df[assignments_df["patient_id"] == pid].index,
                        inplace=True)

    print("Patient discharged successfully.")


# ----------------------------------------------------
# Doctor Management
# ----------------------------------------------------
def add_doctor():
    global doctors_df

    did = get_nonempty("Doctor ID: ")
    if did in doctors_df["doctor_id"].values:
        print("Doctor ID already exists.")
        return

    name = get_nonempty("Name: ")
    spec = get_nonempty("Specialization: ")

    new_row = pd.DataFrame([[did, name, spec]], columns=doctors_df.columns)
    doctors_df = pd.concat([doctors_df, new_row], ignore_index=True)

    print("Doctor added successfully.")


def search_doctor():
    did = get_nonempty("Enter Doctor ID: ")
    result = doctors_df[doctors_df["doctor_id"] == did]

    print(result if not result.empty else "Doctor not found.")


def display_doctors():
    if doctors_df.empty:
        print("No doctors available.")
        return

    print("\n--- Doctors List ---")
    print(doctors_df.to_string(index=False))


# ----------------------------------------------------
# Assign Doctor to Patient
# ----------------------------------------------------
def assign_doctor():
    global assignments_df

    pid = get_nonempty("Patient ID: ")
    did = get_nonempty("Doctor ID: ")

    if pid not in patients_df["patient_id"].values:
        print("Patient not found.")
        return

    if did not in doctors_df["doctor_id"].values:
        print("Doctor not found.")
        return

    assignments_df = assignments_df[assignments_df["patient_id"] != pid]

    new_row = pd.DataFrame([[pid, did]], columns=assignments_df.columns)
    assignments_df = pd.concat([assignments_df, new_row], ignore_index=True)

    print("Doctor assigned successfully.")


def view_assignments():
    if assignments_df.empty:
        print("No doctor assignments yet.")
        return

    print("\n--- Assignments ---")
    print(assignments_df.to_string(index=False))


# ----------------------------------------------------
# Menu
# ----------------------------------------------------
def main_menu():
    while True:
        print("\n===== HOSPITAL MENU =====")
        print("1. Add Patient")
        print("2. Add Doctor")
        print("3. Assign Doctor")
        print("4. Search Patient")
        print("5. Search Doctor")
        print("6. View All Patients")
        print("7. View All Doctors")
        print("8. Discharge Patient")
        print("9. View Assignments")
        print("0. Exit")
        print("=========================\n")

        choice = input("Enter choice: ")

        try:
            if choice == "1":
                add_patient()

            elif choice == "2":
                add_doctor()

            elif choice == "3":
                assign_doctor()

            elif choice == "4":
                search_patient()

            elif choice == "5":
                search_doctor()

            elif choice == "6":
                display_patients()

            elif choice == "7":
                display_doctors()

            elif choice == "8":
                discharge_patient()

            elif choice == "9":
                view_assignments()

            elif choice == "0":
                print("Goodbye!")
                break

            else:
                print("Invalid choice. Try again.")

        except Exception as e:
            print("Error:", e)


# Run the system
if __name__ == "__main__":
    main_menu()
