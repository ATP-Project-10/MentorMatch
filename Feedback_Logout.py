#4. SESSION FEEDBACK
def session_feedback(mentee):
    divider()
    print("********* SESSION FEEDBACK *********")
    eligible_bookings = []
    for booking in get_my_bookings(mentee):
        if (booking["status"] == "Completed"
                and booking.get("rating") is None):
            eligible_bookings.append(booking)
    selected_booking = select_booking(eligible_bookings)
    if selected_booking is None:
        return
    mentor = get_mentor(selected_booking["mentor_id"])
    print(f"Mentor: {mentor['name']}")
    print(f"Slot: {selected_booking['slot']}")
    while True:
        rating = input("Rate your mentor from 1 to 5: ")
        if rating.isdigit() and 1 <= int(rating) <= 5:
            rating = int(rating)
            break
        print("Invalid rating. Please enter a number from 1 to 5.")
    while True:
        confirm = input("Do you wish to submit this rating? (Y/N): ").strip().upper()
        if confirm == "N":
            print("Feedback cancelled.")
            return
        elif confirm == "Y":
            break
        print("Please enter Y or N.")
    mentor["ratings"].append(rating)
    selected_booking["rating"] = rating
    divider()
    print("Feedback submitted successfully!")
    print(f"Your Rating: {rating}/5")
    print(f"Updated Mentor Rating: {rating_score(mentor['ratings']):.2f}/5")

#5. LOG OUT
def logout(mentee):
    divider()
    while True:
        confirm = input("Are you sure you want to log out? (Y/N): ").strip().upper()
        if confirm == "Y":
            print(f"Goodbye, {mentee['name']}!")
            print("Logged out successfully.")
            divider()
            return True
        elif confirm == "N":
            print("Logout cancelled.")
            return False
        else:
            print("Invalid input. Please enter Y or N.")




### CALLING THE MAIN FUNCTION ###
def MentorMatch():
    heading()
    while True:
        mentee = validate_mentee()
        while mentee is None:
            mentee = validate_mentee()
        while True:
            choice = dashboard()
            
            #BOOK A SLOT
            if choice == "1":
                mentee_skills = book_slot()
                top3 = top3_mentors(mentee_skills)
                selected_mentor = select_mentor(top3)
                if selected_mentor is not None:
                    selected_slot = choose_slot(selected_mentor, mentee)
                    if selected_slot is not None:
                        confirm_booking(selected_mentor, mentee,selected_slot)

            #VIEW MY BOOKINGS
            elif choice == "2":
                view_bookings(mentee)

            #SIMULATE SESSION COMPLETION
            elif choice == "3":
                complete_session(mentee)

            #SESSION FEEDBACK
            elif choice == "4":
                session_feedback(mentee)

            #LOG OUT
            elif choice == "5":
                if logout(mentee):
                    break
            else:
                print("Invalid choice. Please try again.")


MentorMatch()