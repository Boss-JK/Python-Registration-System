from manage import Manage

# Prints all members in the database
def print_members(members):
    for member in members:
        print(
            f"Student ID: {member['student_id']} | First Name: {member['firstname']} | Last Name: {member['lastname']} | "
            f"Year: {member['year_of_study']} | Programming Language: {member['programming_language']} | "
            f"Guild_Class: {member['class_guild']} | Skill Level: {member['skill_level']} | Technical Requirements: {member['technical_requirements']}"
        )

def main():
    manage = Manage()

    while True:
        print("\n=== Guild Registration ===")
        print("1. Register a new member")
        print("2. Display all members")
        print("3. Search for a member")
        print("4. Update a member")
        print("5. Delete a member")
        print("6. Exit")

        choice = input("Enter your choice (1 to 6): ")

        if  choice == '1':
            student_id = input("Enter student ID: ")
            firstname = input("Enter first name: ")
            lastname = input("Enter last name: ")
            year_of_study = input("Enter year of study: ")
            programming_language = input("Enter programming language: ")
            class_guild = input("Enter guild class: ")
            skill_level = input("Enter skill level: ")
            technical_requirements = input("Enter technical requirements: ")
            
            member = manage.register_member(student_id, firstname, lastname, year_of_study, programming_language, class_guild, skill_level, technical_requirements)
            if member:
                print("Member Registered Successfully!")
            else:
                print("ERROR!! A member with this student ID already exists")

        elif choice == '2':
            print("\n=== All Registered Members ===")
            members = manage.get_all_members()
            if members:
                print_members(members)
            else:
                print("NO members found in the database")

        elif choice == '3':
            student_id = input("Enter student ID to search for a member:")
            member = manage.search_member(student_id)
            if member:
                print("Found Member: ")
                print_members([member])
            else:
                print("Member Not Found")

        elif choice =='4':
            student_id = input("Enter student ID to update a member:")
            member = manage.search_member(student_id)
            if member:
                print("Found Member: ")
                print_members([member])
                print("\nEnter new updates/corrections (leave blank to keep current value):")
                firstname = input(f"Enter first name [{member['firstname']}]: ") or member['firstname']
                lastname = input(f"Enter last name [{member['lastname']}]: ") or member['lastname']
                year_of_study = input(f"Enter year of study [{member['year_of_study']}]: ") or member['year_of_study']
                programming_language = input(f"Enter programming language [{member['programming_language']}]: ") or member['programming_language']
                class_guild = input(f"Enter guild class [{member['class_guild']}]: ") or member['class_guild']
                skill_level = input(f"Enter skill level [{member['skill_level']}]: ") or member['skill_level']
                technical_requirements = input(f"Enter technical requirements [{member['technical_requirements']}]: ") or member['technical_requirements']

                updated_member = manage.update_member(student_id, firstname, lastname, year_of_study, programming_language, class_guild, skill_level, technical_requirements)
                if updated_member:
                    print("Member Updated Successfully!")
                else:
                    print("ERROR!! Could not update the member")
            else:
                print("Member Not Found")

        elif choice == '5':
            student_id = input("Enter Student ID to delete a member:")
            member = manage.search_member(student_id)
            if member:
                print("Found Member: ")
                print_members([member])
                confirm = input("Are you sure you want to delete this member? (yes/no): ")
                if confirm.lower() == 'yes':
                    if manage.delete_member(student_id):
                        print("Member Deleted Successfully!")
                    else:
                        print("ERROR!! Could not delete the member")
                else:
                    print("Deletion Cancelled")
            else:
                print("Member Not Found")

        elif choice == '6':
            print("EXIT")
            break 

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()