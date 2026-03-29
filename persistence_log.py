file_name = "database.txt"


# Create to add blockers
def add_blocker():
    blocker = input("Enter your Daily Blocker: ")

    if blocker.strip() == "":
        print("No data entered.\n")
        return

    with open(file_name, "a") as file:
        file.write(blocker + "\n")

    print("Blocker saved successfully.\n")



# Read to fetch blockers

def fetch_blockers():
    try:
        with open(file_name, "r") as file:
            lines = file.readlines()

            if len(lines) == 0:
                print("Blocker were not found\n")
            else:
                print("\n***Team Daily Blockers***")
                for i, line in enumerate(lines, 1):
                    print(f"{i}. {line.strip()}\n")
                

    except FileNotFoundError:
        print("Error! database.txt doesn'ot exist\n")



# Overwrite blockers

def overwrite_file():
    try:
        with open(file_name, "r"):
            confirm = input("Warning! This will overwrite all blockers. Continue? (yes/no): ").lower()

            if confirm != "yes":
                print("Operation cancelled\n")
                return

    except FileNotFoundError:
        print("File doesn't exist. A new file will be created\n")

    with open(file_name, "w") as file:
        file.write("")

    print("File overwritten successfully.\n")



# Menu

def main():
    while True:
        print("*** Team Daily Status System ***")
        print("1. Add Blocker")
        print("2. Fetch Blockers")
        print("3. Overwrite File")
        print("4. Exit")

        option = input("Choose an option: ")

        if option == "1":
            add_blocker()
        elif option == "2":
            fetch_blockers()
        elif option == "3":
            overwrite_file()
        elif option == "4":
            print("Exiting of system")
            break
        else:
            print("Invalid option. Try again\n")

# Run
main()

"""
Reports:

I will reach out to the team via slack because the error is urgent and needs quick help
I will use email to explain the file error clearly and give more details
I will report the issue in jira to track the problem and find a solution


How it works:

This script uses persistence to save information in a file. The user also can fetch the data 
to see all saved blockers. On the other hands, the system asks before overwrite the file to avoid losing data. If there 
is a problem I can reach out to the team for help.
"""