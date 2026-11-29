from view_collection import view_collection
from add_media import add_media
from update_media import update_media
from delete_media import delete_media


def display_menu():
    print("\n===== Physical Media Tracker =====")
    print("1. View collection")
    print("2. Add media")
    print("3. Update media")
    print("4. Delete media")
    print("5. Exit")


def main():
    while True:
        display_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            view_collection()

        elif choice == "2":
            add_media()

        elif choice == "3":
            update_media()

        elif choice == "4":
            delete_media()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()