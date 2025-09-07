import random

# Doctor information
doctor = "Dr. Ali Karimi"

# Working days
working_days = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday"]

# Days that are fully booked
full_days = ["Monday", "Tuesday"]  # These days are full, cannot book

# Available days are working days excluding full days
available_days = [day for day in working_days if day not in full_days]

# All available appointment hours
all_hours = ["08:00", "09:00", "10:00", "11:00", "12:00", "13:00", "14:00"]

# Keep track of hours already taken
taken_hours = []

def book_appointment():
    # Ask user for personal information
    name = input("Enter your first name: ")
    surname = input("Enter your surname: ")
    age = input("Enter your age: ")
    
    # Show available days
    print("Available days for appointment:", ", ".join(available_days))
    
    # Ask user to choose a day
    while True:
        day = input("Enter the day you want to book: ")
        if day not in available_days:
            print("Sorry, that day is full. Please choose another day.")
        else:
            break
    
    # Select a random available hour that has not been taken
    available_hours = [h for h in all_hours if h not in taken_hours]
    if not available_hours:
        print("Sorry, all hours are taken!")
        return
    
    # Randomly assign a time
    hour = random.choice(available_hours)
    taken_hours.append(hour)
    
    # Show the booked appointment
    print(f"Appointment booked successfully for {name} {surname}, age {age}.")
    print(f"Day: {day}, Time: {hour}, with {doctor}")

# Run the program
book_appointment()