from appointments import *
from utils import *
import json
import os

exit_program = False
data = open_appointments_file() #Obtain the data of the patients
urgent_list = create_urgent_list(data)

while exit_program==False:
    print("\nWelcome to the emergency plan program. In this program we will attend only the patients that need extractions and those extractions are urgent. The patients will be sorted by date. Do you want to: \nPress 1 to create an appointment \nPress 2 to see information about the urgent patients that need extractions\nPress 3 to see information about all the patients\nPress 4 to attend the next patient in queue\nExit program press 5")
    result = validate_number(1, 5)
    if result == 1:
        patient = Patient(None, None, None, None, None, None, None, None, None)
        data = patient.create_appointment()    
        data = sort_by_date(data) 
        urgent_list = create_urgent_list(data) 
        with open("appointments_database.json", "w") as file:
            json.dump(data, file)  # store the information returned from the create_appointment function in the patient's appointment JSON file that will have all the appointments
        # patients.append(self)
    elif result == 2:
        print("\nPress 1 if you want to see the total number of urgent patients that need extractions\nPress 2 to see the complete information of the urgent patients that need extractions.")
        result = validate_number(1, 2)
        if result == 1:
            print(f"The urgent patients awaiting for extractions are: {len(urgent_list)}")    
        if result == 2:    
            if urgent_list:
                print("Complete information of the urgent patients awaiting for extractions:")
                for patient in urgent_list:
                    print("\n")
                    for key, value in patient.items():
                        print(f"{key}: {value}")
            else:
                print("There are no urgent patients awaiting for extractions.")
    elif result == 3:
        print("\nPress 1 if you want to see the total number of patients \nPress 2 to see the complete information of all patients.")
        result = validate_number(1, 2)
        if result == 1:
            print(f"The total number of patients are: {len(data)}")    
        if result == 2: 
            if data:   
                print("Complete information of all patients:")
                for patient in data:
                    print("\n")
                    for key, value in patient.items():
                        print(f"{key}: {value}")
            else:
                print("There are no patients at all.")
    elif result == 4:
        data = call_next_patient(urgent_list, data)
        with open("appointments_database.json", "w") as file:
            json.dump(data, file)  # store the information returned from the create_appointment function in the patient's appointment JSON file that will have all the appointments
        urgent_list = create_urgent_list(data) #recreate the urgent_list from the current data
    elif result == 5:
        print("Closing the program")
        exit_program = True
    

