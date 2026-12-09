Database = {
            "Mentors": [
                        {"id":"M001", "name":"Chadji P.T.", "skills":["Finance", "SQL", "Statistics"], "experience": 8, "ratings": [4, 5, 3, 4, 5], "capacity": 3, "slots":[]}, 
                        {"id":"M002", "name":"Jeetiye Seekhs", "skills":["ML", "SQL", "Python"], "experience": 6, "ratings": [4, 5, 2, 5, 5], "capacity": 3, "slots":[]},
                        {"id":"M003", "name":"Lee-kee bhatt", "skills":["Economics", "Python", "Statistics"], "experience": 10, "ratings": [5, 5, 2, 5, 3], "capacity": 3, "slots":[]},
                        {"id":"M004", "name":"Sukhdeep Aundhiznats", "skills":["Finance", "Research", "ML"], "experience": 5, "ratings": [5, 4, 5, 5, 5], "capacity": 3, "slots":[]},
                        {"id":"M005", "name":"Ben Dover", "skills":["Research", "Economics", "SQL"], "experience": 9, "ratings": [5, 4, 2, 5, 4], "capacity": 3, "slots":[]}
                       ],

            "Mentees": [
                         {'id': 'UG26001',
                          'name': 'Aakash Raut',
                          'skills': ['Python', 'ML'],
                          'slots': []},
                         {'id': 'UG26002',
                          'name': 'Vihaan Dev Burman',
                          'skills': ['Finance', 'Economics'],
                          'slots': []},
                         {'id': 'UG26003',
                          'name': 'Keshav Taneja',
                          'skills': ['Python', 'SQL'],
                          'slots': []},
                         {'id': 'UG26004',
                          'name': 'Aditya Gaikwad',
                          'skills': ['Statistics', 'Research'],
                          'slots': []},
                         {'id': 'UG26005',
                          'name': 'Uppu Gautam Sathvik',
                          'skills': ['ML', 'Research'],
                          'slots': []},
                         {'id': 'UG26006',
                          'name': 'Rulon Menezes',
                          'skills': ['Economics', 'Excel'],
                          'slots': []},
                         {'id': 'UG26007',
                          'name': 'Eklavya Katiyar',
                          'skills': ['Python', 'Statistics'],
                          'slots': []},
                         {'id': 'UG26008',
                          'name': 'Anik Biswas',
                          'skills': ['Finance', 'Research'],
                          'slots': []},
                         {'id': 'UG26009',
                          'name': 'Nathuram Godse',
                          'skills': ['SQL', 'ML'],
                          'slots': []},
                         {'id': 'UG26010',
                          'name': 'Mohandas Karamchand Gandhi',
                          'skills': ['Graphic Design'],
                          'slots': []},
                       ],

            "Skills" : ["Python", "ML", "Finance", "Economics", "SQL", "Statistics", "Research"],
  
            "Slots" : {
                        "MON_14":["MON_14_MORN", "MON_14_EVEN"], 
                        "TUE_15":["TUE_15_MORN", "TUE_15_EVEN"], 
                        "WED_16":["WED_16_MORN", "WED_16_EVEN"], 
                        "THU_14":["THU_14_MORN", "THU_14_EVEN"], 
                        "FRI_16":["FRI_16_MORN", "FRI_16_EVEN"]
                      },

            "Bookings": []
            
            }



#HOME PAGE FUNCTIONS


def Quit():
        print("Thank you for using Mentor Match. Goodbye!")
        exit()

def divider():
        print("==================================================")
        print()

def heading():
        print("********** MENTOR MATCH **********")
        print("**********  Mentor-Mentee Allocation System  **********")
        divider()
        print("For UG Batch 2026-2027: Roll Numbers UG26001-UG26010")

def validate_mentee():
    print("********* LOG IN *********")
    print()
    mentee_id = input("Please enter your Roll Number, press Q to quit: ").strip().upper()
    if mentee_id == "Q":
        Quit()
    for mentee in Database["Mentees"]:
        if mentee["id"] == mentee_id:
            print(f"Welcome {mentee['name']}! You are a registered mentee.")
            return mentee
    print("Invalid Roll Number. Please try again.")
    return None
    
def dashboard():
    divider()
    print("********* DASHBOARD *********")
    print()
    print("1. Book a Slot")
    print("2. View My Bookings")
    print("3. Simulate Session Completion")
    print("4. Session Feedback")
    print("5. Log Out")

    choice = input("Please enter your choice (1-5), press Q to quit: ").strip().upper()

    if choice == "Q":
        Quit()

    return choice