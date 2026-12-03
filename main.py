
from pet_package.pet import Pet

def display_menu():
    print("\n====== TamaGotchi ======")
    print("1. Check pet status")
    print("2. Teach pet a sound")
    print("3. Advance' time")
    print("4. Hear pet's sound")
    print("5. Exit")
    print("========================")

def main():
    pet = Pet("Max")

    while True:
        display_menu()

        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            # Display pet status

            print("Pet info: ",pet)

        elif choice == "2":
            sound = input("Enter a sound to teach your pet: ").strip()

            if sound:
                pet.teach(sound)
            else:
                print("Please enter a sound: ")                

        elif choice == "3":
            pet.mood()

        elif choice == "4":
            pet.clock_tick()

        elif choice == "5":
            print(pet.get_sound())

        elif choice == "6":
            print("Thanks for playing TamaGotchi!")
            break

        else:
            print("Invalid selection. Please choose 1-5.")

if __name__ == "__main__":
    main()
