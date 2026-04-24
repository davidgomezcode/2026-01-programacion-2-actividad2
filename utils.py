import json
import os
from datetime import datetime


def validate_number(min_val, max_val):# Function to evaluate the correctness of the user input
    while True:
        data = input()
        if data.isdigit() and min_val <= int(data) <= max_val:
            return int(data)
        if max_val == float('inf'):
            print("Please enter a valid number")        
        else:
            print(f"Please type an integer between {min_val} and {max_val} in relation to the instructions above")
                    
def open_appointments_file(): #Function to open the appointments file
    if os.path.exists("appointments_database.json"): # Check if the file where the data will be stored exists and open it
        with open("appointments_database.json", "r") as file:
            data = json.load(file)  # reads JSON file and converts it to a Python list
        return data
    else:
        print("There are not any appointments stored yet. Press 1 in the main menu if you want to create the first appointment.")
        return []    

def validate_string ():
    while True:
        data = input()
        numberFound = False
        for element in data:
            if element.isdigit():
                print("Invalid words. They shouldn't contain numbers.")
                numberFound = True 
                break
        if numberFound == False:
            return data

def sort_by_date(data): #function that sorts all patients by date
    data.sort(key = lambda appointment : datetime.strptime(appointment["date"], "%Y/%m/%d/%H:%M")) #We organize the appointment list by date 
    return data

def create_urgent_list(data): # function that creates the urgent list patients from the general list of patients. The urgent list is composed by the patients that have extractions and are urgent.
    # lambda data : [element for element in data if element['priority'] == 'urgent' and element["type_of_care"] == 'Extractions']
    filtered_list = [] 
    for element in data:
        if element['priority'] == 'urgent' and element["type_of_care"] == 'Extractions':#if the patient need extractions and is urgent
            filtered_list.append(element)#It will be added to the list
    return filtered_list

def call_next_patient(urgent_list, data):
    if len(urgent_list) > 0: # if there is one urgent patient that needs extraction, then we see them first
        next_patient = urgent_list[0]
        print(f"The patient {next_patient["name"]} is going to be seen now by the dentist.")
        data.remove(next_patient)
        return data
    else: # if there are no urgent patients that need extractions, the dentist see the rest of the patients in date order 
        if len(data) > 0: #If there are patients in the general list, the next one will be seen by the dentist.     
            print(f"There are no urgent patients that need extractions, the normal attentions is resumed.")
            next_patient = data[0]
            print(f"The patient {next_patient["name"]} is going to be seen now by the dentist.")
            data.remove(next_patient)
            return data
        else: #if there are none, then that would be reported to the user of the program. 
            print("There are no patients awaiting to be seen by the doctor, the agenda is completely free.")
            return data