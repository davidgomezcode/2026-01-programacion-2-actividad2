# Dental Clinic Appointment Management System - Contingency Plan for Urgent Extraction Patients

## Academic Documentation

---

The assignment requires emulating a dental clinic that implements a contingency plan for patients with pending urgent extraction appointments. The program must:

1. Generate a prioritized patient stack (Pila) containing only urgent extraction patients, ordered by nearest date. With the teacher the agreement is that this part will be developed with a special queue that contains the urgent patients that need extractions.
2. Produce a report from that special queue so the clinic can call and attend patients with priority sorted by the date (starting in the nearest).
3. Manage the daily general agenda through an attendance queue (Cola), attending patients in strict date order.

---

## Project File Structure

| File                         | Responsibility                                                              |
| ---------------------------- | --------------------------------------------------------------------------- |
| `main.py`                    | Entry point. Menu loop, user interaction, data persistence.                 |
| `appointments.py`            | `Patient` class. Appointment creation with full input validation.           |
| `utils.py`                   | Utility functions: file handling, sorting, filtering, patient attendance.   |
| `appointments_database.json` | Persistent storage. All appointments stored as a JSON list of dictionaries. |

---

## How Each Requirement Is Solved

### Requirement 1 — Only urgent extraction patients are attended with priority

**Solved by:** `create_urgent_list(data)` in `utils.py`

This function iterates over the complete appointments list and returns a new list containing only the patients that simultaneously meet two conditions: their `type_of_care` is `"Extractions"` and their `priority` is `"urgent"`. All other patients are excluded.

```python
def create_urgent_list(data):
    filtered_list = []
    for element in data:
        if element['priority'] == 'urgent' and element["type_of_care"] == 'Extractions':
            filtered_list.append(element)
    return filtered_list
```

This list is initialized before the main menu loop and rebuilt every time the underlying data changes, ensuring it always reflects the current state of appointments. Option 4 of the general menu uses the function `call_next_patient`, which calls patients from this urgent list first, and only if this special urgent list is empty will the rest of the patients be called.

```python
def call_next_patient(urgent_list, data):
    if len(urgent_list) > 0: # if there is one urgent patient that needs extraction, then we see them first
        next_patient = urgent_list[0]
        print(f"The patient {next_patient['name']} is going to be seen now by the dentist.")
        data.remove(next_patient)
        return data
    else: # if there are no urgent patients that need extractions, the dentist see the rest of the patients in date order
        if len(data) > 0: #If there are patients in the general list, the next one will be seen by the dentist.
            print(f"There are no urgent patients that need extractions, the normal attentions is resumed.")
            next_patient = data[0]
            print(f"The patient {next_patient['name']} is going to be seen now by the dentist.")
            data.remove(next_patient)
            return data
        else: #if there are none, then that would be reported to the user of the program.
            print("There are no patients awaiting to be seen by the doctor, the agenda is completely free.")
            return data
```

---

### Requirement 2 — The list is ordered from nearest to furthest date

**Solved by:** `sort_by_date(data)` in `utils.py`

This function sorts the complete appointments list in place by converting each appointment's date string into a `datetime` object for accurate chronological comparison. Since `create_urgent_list` derives its list from the already-sorted `data`, the urgent list inherits this ordering automatically.

```python
def sort_by_date(data):
    data.sort(key=lambda appointment: datetime.strptime(appointment["date"], "%Y/%m/%d/%H:%M"))
    return data
```

`sort_by_date` is called in `main.py` immediately after every new appointment is created, therefore it assures that when all the patient data is stored in the JSON file, it is chronologically ordered.

---

### Requirement 3 — Generate a report so the clinic can call customers and provide priority care

**Solved by:** `urgent_list`, and menu options 2 and 4 in `main.py`

`urgent_list` contains all the patients that meet the two criteria of being urgent extractions. Option 2 provides two reporting views of the urgent patient list:

- **Sub-option 1:** Displays the total count of urgent extraction patients currently in the stack.
- **Sub-option 2:** Displays the complete information of every urgent extraction patient, in date order, so clinic staff can identify and call them with priority.

```python
elif result == 2:
    if result == 1:
        print(f"The urgent patients awaiting for extractions are: {len(urgent_list)}")
    if result == 2:
        if urgent_list:
            for patient in urgent_list:
                for key, value in patient.items():
                    print(f"{key}: {value}")
        else:
            print("There are no urgent patients awaiting for extractions.")
```

Option 4, through the function `call_next_patient(urgent_list, data)`, prioritizes calls to patients on the `urgent_list`; only after this list is empty will the system attend the remaining patients.

---

### Requirement 4 — Attend patients through a queue in strict date order

**Solved by:** `call_next_patient(urgent_list, data)` in `utils.py`, called from menu option 4 in `main.py`

This function implements the attendance queue logic with the following priority hierarchy:

1. **If there are urgent extraction patients**, the one with the nearest date is attended first. This fulfills the contingency plan requirement.
2. **If there are no urgent patients**, the next patient in the general agenda is attended, maintaining strict date order for all other appointments.
3. **If there are no patients at all**, the clinic is notified that the agenda is clear.

After attending a patient, `main.py` immediately removes them from the persistent JSON file and rebuilds the urgent list from the updated data, keeping all three representations — `data`, `urgent_list`, and the JSON file — synchronized.

```python
# In main.py, option 4:
data = call_next_patient(urgent_list, data)
with open("appointments_database.json", "w") as file:
    json.dump(data, file)
urgent_list = create_urgent_list(data)
```

---

### The code also creates appointments with full data validation, even though it is not a requirement for the activity.

**Solved by:** `Patient.create_appointment()` in `appointments.py`

The method collects all required patient and appointment data through a validated input loop. It does not accept the appointment as complete until the user explicitly confirms all data is correct. Input validation is handled by two utility functions:

- `validate_number(min_val, max_val)` — rejects non-integer input and enforces numeric ranges.
- `validate_string()` — rejects strings containing numeric characters, used for patient names.

The method also calculates the total appointment cost based on the patient type (EPS, Prepaid Medicine, or Private Pay) and the type and quantity of care required.

---

## Data Flow Summary

```
User creates appointment
        ↓
Patient.create_appointment() → returns updated data list
        ↓
sort_by_date(data) → data sorted chronologically
        ↓
create_urgent_list(data) → urgent_list rebuilt
        ↓
JSON file updated with current data
        ↓
Menu options 2 and 3 read from urgent_list and data
        ↓
Option 4: call_next_patient() → attends next patient, urgent extractions first, then removes from data
        ↓
JSON file updated → urgent_list rebuilt
```

---

## Single Source of Truth

All program state derives from `data` — the list loaded from `appointments_database.json` at startup. The `urgent_list` is always a derived, filtered view of `data` and is never modified directly. This design ensures consistency: any change to `data` is immediately reflected in the urgent list and persisted to disk.
