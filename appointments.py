from utils import *
import json
import os

class Patient: 
    def __init__(self, name, id_patient, mobile, type_of_patient, type_of_care, quantity_of_care, priority, date, total_price):
        self.name = name
        self.id_patient = id_patient
        self.mobile = mobile
        self.type_of_patient = type_of_patient
        self.type_of_care = type_of_care
        self.quantity_of_care = quantity_of_care
        self.priority = priority
        self.date = date
        self.total_price = total_price

    def create_appointment(self):
        appointment_completed = False #The cycle will be executed until the user says that all the data is provided correctly 
        while (appointment_completed == False):
            print(f"Welcome, please enter the data related to the patient and their appointment")
            # We validate the string rejecting it when it contains numbers and asks again for the name of the patient
            print("Enter the name of the patient: ")
            self.name = validate_string()
            
            #Obtain the identity number of the patient
            print("Identity number (Do not include dots, letters or special characters): ") #We ask for the identity number
            self.id_patient = validate_number(0, float('inf')) #Validate it is a number
            
            #Obtain the mobile of the patient
            print("Mobile number: ")
            self.mobile = validate_number(0, float('inf')) #Validate it is a number
            
            #Obtain in the type of patient
            print("Choose a number. Does the patient come from: \nEPS, press 1 \nPrepaid Medicine press 2 \nPrivate Pay press 3")
            result = validate_number(1, 3)
            if result == 1: #EPS
                self.type_of_patient = "EPS"
            elif result == 2: #Prepaid Medicine
                self.type_of_patient = "Prepaid Medicine"
            elif result == 3:#Private Pay
                self.type_of_patient = "Private Pay"
            
            #Obtain the type of care
            print("Please choose a number indicating the type of care that the patient needs: \nCleaning press 1\nDiagnosis press 2\nFillings press 3\nExtractions press 4")
            result = validate_number(1, 4)
            if result == 1:
                self.type_of_care = "Cleaning"
                self.quantity_of_care = 1
            elif result == 2: 
                self.type_of_care = "Diagnosis"
                self.quantity_of_care = 1
            elif result == 3: 
                self.type_of_care = "Fillings"
                print("How many Fillings does the patient need? Choose a number between 1 and 32")
                self.quantity_of_care = validate_number(1, 32) # Maximum 32 since that is the total of human teeth              
            elif result == 4: 
                self.type_of_care = "Extractions"
                print("How many Extractions does the patient need? Choose a number between 1 and 32")
                self.quantity_of_care = validate_number(1, 32) # Maximum 32 since that is the total of human teeth
            
            #Obtain the urgency level
            print("Choose a number. The urgency level of the situation is:\nNormal press 1\nUrgent press 2")
            result = validate_number(1, 2)
            if result == 1:
                self.priority = "normal"
            elif result == 2:
                self.priority = "urgent"
            
            #Obtain the date
            print("Please provide the appointment date in the format year/month/day/hour in numbers, like this 0000/00/00/00:00. Only use numbers. The hour is in 24 hour format")
            print("Year: (provide a number between 2026 and 2027.)")
            result = validate_number(2026, 2027)
            self.date = str(result)           
            print("Month: ")
            result = validate_number(1, 12)
            self.date = self.date + "/" + str(result)
            print("Day: ")
            result = validate_number(1, 31)
            self.date = self.date + "/" + str(result)    
            print("Hour in 24 hour format: (Valid hours are only between 8 and 22) ")
            result = validate_number(8, 22)
            self.date = self.date + "/" + str(result)    
            print("Minutes: ")
            result = validate_number(0, 59)
            self.date = self.date + ":" + str(result)                

            #Determine the cost of the appointment:
            base_cost = 0
            care_cost = 0
            if self.type_of_patient == "EPS":
                base_cost = 5000
                if self.type_of_care == "Fillings" or self.type_of_care == "Extractions": 
                    care_cost = 40000 * self.quantity_of_care
            if self.type_of_patient == "Prepaid Medicine":
                base_cost = 30000  
                if self.type_of_care == "Fillings" or self.type_of_care == "Extractions":
                    care_cost = 10000 * self.quantity_of_care
            if self.type_of_patient == "Private Pay":
                base_cost = 80000
                if self.type_of_care == ("Cleaning"):
                    care_cost = 60000 * self.quantity_of_care
                if self.type_of_care == ("Diagnosis"):
                    care_cost = 50000 * self.quantity_of_care
                if self.type_of_care == ("Fillings"):
                    care_cost = 80000 * self.quantity_of_care
                if self.type_of_care == ("Extractions"):
                    care_cost = 100000 * self.quantity_of_care
            self.total_price = base_cost + care_cost
            
            #Show the information gathered to the user 
            print("This is the data you provided:") 
            for key, value in vars(self).items():
                print(f"{key}: {value}")
            
            #Check completeness of data and make the user confirm if it is right or if it has to be provided again
            print("\n\nIs the data completed?\nYes press 1\nNo press 2\n\nIf you don't choose yes (the number 1), all the data has to be provided again. ")
            
            result = validate_number(1,2)
            if result == 1:
                appointment_completed = True #If the user choose one, then the data is complete
                data = open_appointments_file() # Check if the file where the data will be stored exists and open it (If the JSON file does not exist, create an empty list to store the first appointment)                             
                data.append(vars(self)) # Add the appointment to the created (or already existing) list
                return data # return the sorted completed data so it can be stored from the main file, option 1. 
            
            
            
                
        
        
        
        
        
        


            
        
        