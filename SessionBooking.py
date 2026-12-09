def available_slots(mentor, mentee):
    available = {}
    for day, slots in Database["Slots"].items():
        free_slots = []
        for slot in slots:
            if slot not in mentor["slots"] and slot not in mentee["slots"]:
                free_slots.append(slot)
        if free_slots:
            available[day] = free_slots
    return available

def choose_slot(mentor, mentee):
    divider()
    print("********* AVAILABLE SLOTS *********")
    print(f"Selected Mentor: {mentor['name']}")
    print(f"Remaining Capacity: {mentor['capacity']}")
    if mentor["capacity"] <= 0:
        print("This mentor has reached maximum capacity.")
        return None
    available = available_slots(mentor, mentee)
    if not available:
        print("No slots are available.")
        return None
    days = list(available.keys())

    # DAY SELECTION
    print("\nAvailable Days:")
    for i, day in enumerate(days, start=1):
       print(f"{i}. {day}")
    while True:
        choice = input("Please select a day: ")
        if choice.isdigit() and 1 <= int(choice) <= len(days):
            selected_day = days[int(choice)-1]
            break

        print("Invalid day. Please try again.")

    # MORNING OR EVENING SELECTION
    slots = available[selected_day]
    print("\nAvailable Time Slots:")
    for i, slot in enumerate(slots, start=1):
        if slot.endswith("_MORN"):
            print(f"{i}. Morning")
        elif slot.endswith("_EVEN"):
            print(f"{i}. Evening")
    while True:
        choice = input("Please select a time slot: ")
        if choice.isdigit() and 1 <= int(choice) <= len(slots):
            selected_slot = slots[int(choice)-1]
            break
        print("Invalid slot. Please try again.")
    divider()
    print("********* CONFIRM BOOKING *********")
    print(f"Mentee: {mentee['name']}")
    print(f"Mentor: {mentor['name']}")
    print(f"Selected Slot: {selected_slot}")
    while True:
        confirm = input("Do you wish to confirm the booking? (Y/N): ").strip().upper()
        if confirm == "N":
            print("Booking cancelled.")
            return None
        elif confirm == "Y":
            return selected_slot
        print("Please enter Y or N.")


def confirm_booking(mentor, mentee, slot):
    if slot is None:
        return
    mentor["slots"].append(slot)
    mentor["capacity"] -= 1
    mentee["slots"].append(slot)
    booking = {
        "booking_id": f"B{len(Database['Bookings'])+1:03d}",
        "mentor_id": mentor["id"],
        "mentee_id": mentee["id"],
        "slot": slot,
        "status": "Booked",
        "rating": None}
    Database["Bookings"].append(booking)
    divider()
    print("********* BOOKING SUCCESSFUL *********")
    print(f"Booking ID: {booking['booking_id']}")
    print(f"Mentor: {mentor['name']}")
    print(f"Mentee: {mentee['name']}")
    print(f"Slot: {slot}")