#1. BOOK A SLOT

def book_slot():
    divider()
    print("********* BOOK A SLOT *********")
    print("Available Skills: ", Database["Skills"])
    valid_skills = {skill.upper() for skill in Database["Skills"]}

    while True:
        skills = input("Please enter the skill/s you want to book a slot for (comma-separated): ")
        skills = [skill.strip().upper() for skill in skills.split(",")]
        if all(skill in valid_skills for skill in skills):
            return skills
        print("Invalid skill selection. Please enter skills from the list above.")

#Weightage for each factor in the matching algorithm
W_SKILL = 0.50                                                 
W_RATING = 0.25
W_EXP = 0.25         


def shared_skills(mentee_skills, mentor_skills):
    mentee_skills = {skill.strip().upper() for skill in mentee_skills}
    mentor_skills = {skill.strip().upper() for skill in mentor_skills}

    return len(mentee_skills.intersection(mentor_skills))

def rating_score(ratings):
    return sum(ratings) / len(ratings) if ratings else 0

def experience_score(experience):
    return experience / 10

def calculate_score(mentee_skills):
    for mentor in Database["Mentors"]:
        mentor["score"] = (W_SKILL * shared_skills(mentee_skills, mentor["skills"]) + W_RATING * rating_score(mentor["ratings"]) + W_EXP * experience_score(mentor["experience"]))

def top3_mentors(mentee_skills):
    calculate_score(mentee_skills)

    available_mentors = [mentor for mentor in Database["Mentors"] if mentor["capacity"] > 0]
    return sorted(
        available_mentors,
        key=lambda mentor: mentor["score"],
        reverse=True
    )[:3]

def select_mentor(top3):
    print("********* BEST MATCHES *********")
    if not top3:
        print("No mentors are currently available.")
        return None
    for index, mentor in enumerate(top3, start=1):
        print(f"{index}. {mentor['name']} - Score: {mentor['score']:.2f}")
        print(f"   Remaining Capacity: {mentor['capacity']}")
    while True:
        choice = input(f"Select a mentor (1-{len(top3)}), press Q to quit: ").strip().upper()
        if choice == "Q":
            Quit()
        if choice.isdigit():
            if 1 <= int(choice) <= len(top3):
                return top3[int(choice)-1]
        print("Invalid choice. Please try again.")