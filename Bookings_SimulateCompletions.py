#2. VIEW MY BOOKINGS
def get_mentor(mentor_id):
    for mentor in Database["Mentors"]:
        if mentor["id"] == mentor_id:
            return mentor
    return None

def get_my_bookings(mentee):
    bookings = []
    for booking in Database["Bookings"]:
        if booking["mentee_id"] == mentee["id"]:
            bookings.append(booking)
    return bookings

def view_bookings(mentee):
    divider()
    print("*** MY BOOKINGS ***")
    print(f"Mentee: {mentee['name']}")
    bookings = get_my_bookings(mentee)
    if not bookings:
        print("You have no bookings yet.")
        return
    for booking in bookings:
        mentor = get_mentor(booking["mentor_id"])
        divider()
        print(f"Booking ID: {booking['booking_id']}")
        print(f"Mentor: {mentor['name']}")
        print(f"Slot: {booking['slot']}")
        print(f"Status: {booking['status']}")
        if booking.get("rating") is not None:
            print(f"Rating Given: {booking['rating']}/5")
        else:
            print("Feedback: Not submitted")
    divider()

def select_booking(bookings):
    if not bookings:
        print("No eligible bookings found.")
        return None
    for i, booking in enumerate(bookings, start=1):
        mentor = get_mentor(booking["mentor_id"])
        print(f"{i}. {booking['booking_id']} | "
              f"Mentor {mentor['name']} | "
              f"{booking['slot']}")

    while True:
        choice = input("Select a booking, press B to go back: ").strip().upper()
        if choice == "B":
            return None
        if choice.isdigit():
            if 1 <= int(choice) <= len(bookings):
                return bookings[int(choice)-1]
        print("Invalid choice. Please try again.")


#3. SIMULATE SESSION COMPLETION
def complete_session(mentee):
    divider()
    print("*** SESSION COMPLETION ***")
    pending_bookings = []
    for booking in get_my_bookings(mentee):
        if booking["status"] == "Booked":
            pending_bookings.append(booking)
    selected_booking = select_booking(pending_bookings)
    if selected_booking is None:
        return
    while True:
        confirm = input(
            "Mark this session as completed? (Y/N): "
        ).strip().upper()
        if confirm == "N":
            print("Operation cancelled.")
            return
        elif confirm == "Y":
            break
        print("Invalid input. Please enter Y or N.")
    mentor = get_mentor(selected_booking["mentor_id"])
    selected_booking["status"] = "Completed"
    mentor["capacity"] += 1
    divider()
    print("Session completed successfully!")
    print(f"Booking ID: {selected_booking['booking_id']}")
    print(f"Mentor: {mentor['name']}")
    print(f"Remaining Mentor Capacity: {mentor['capacity']}")
    print("You can now submit feedback from the dashboard.")