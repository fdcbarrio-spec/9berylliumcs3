# create parent class Patient
class Patient:
    # constructor to initialize patient information
    def __init__(self, name, bill_amount):
        self.__name = name
        self.__bill_amount = bill_amount

    # getter method to return the patient's name
    def get_name(self):
        return self.__name

    # setter method to update the patient's name
    def set_name(self, name):
        self.__name = name

    # getter method to return the bill amount
    def get_bill_amount(self):
        return self.__bill_amount

    # setter method to update the bill amount
    def set_bill_amount(self, bill_amount):
        self.__bill_amount = bill_amount

    # method to calculate the original bill
    def calculate_bill(self):
        return self.__bill_amount

    # method to display the patient type
    def display_patient_type(self):
        print("Patient Type: Regular Patient")


# create child class SeniorPatient
class SeniorPatient(Patient):
    # override the calculate_bill method to apply a 20% discount
    def calculate_bill(self):
        return self.get_bill_amount() * 0.80

    # override the display_patient_type method
    def display_patient_type(self):
        print("Patient Type: Senior Citizen")


# create child class PhilhealthPatient
class PhilhealthPatient(Patient):
    # override the calculate_bill method to apply a 15% discount
    def calculate_bill(self):
        return self.get_bill_amount() * 0.85

    # override the display_patient_type method
    def display_patient_type(self):
        print("Patient Type: PhilHealth Member")


# main program:
print("Hospital Billing System")
print("-----------------------")

# create object Patient (regular patient)
patient1 = Patient("Juan Dela Cruz", 15000)

# display regular patient info
print("\nPatient Name:", patient1.get_name())
patient1.display_patient_type()
print("Original Bill: ₱{:,.2f}".format(patient1.get_bill_amount()))
print("Final Bill: ₱{:,.2f}".format(patient1.calculate_bill()))

# create object SeniorPatient
patient2 = SeniorPatient("Maria Santos", 15000)

# display senior patient info
print("\nPatient Name:", patient2.get_name())
patient2.display_patient_type()
print("Original Bill: ₱{:,.2f}".format(patient2.get_bill_amount()))
print("Final Bill: ₱{:,.2f}".format(patient2.calculate_bill()))

# create object PhilhealthPatient
patient3 = PhilhealthPatient("Pedro Reyes", 15000)

# display philhealth patient info
print("\nPatient Name:", patient3.get_name())
patient3.display_patient_type()
print("Original Bill: ₱{:,.2f}".format(patient3.get_bill_amount()))
print("Final Bill: ₱{:,.2f}".format(patient3.calculate_bill()))
