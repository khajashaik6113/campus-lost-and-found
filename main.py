lost_items = []
found_items = []

while True:
    print("\n================================")
    print("     CAMPUS LOST & FOUND")
    print("================================")
    print("1. Report Lost Item")
    print("2. Report Found Item")
    print("3. View Lost Items")
    print("4. View Found Items")
    print("5. Search Items")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        item = input("Enter lost item name: ")
        location = input("Where did you lose it? ")
        lost_items.append({"item": item, "location": location})
        print("✅ Lost item reported successfully!")

    elif choice == "2":
        item = input("Enter found item name: ")
        location = input("Where did you find it? ")
        found_items.append({"item": item, "location": location})
        print("✅ Found item reported successfully!")

    elif choice == "3":
        print("\n--- LOST ITEMS ---")

        if len(lost_items) == 0:
            print("No lost items reported.")
        else:
            for lost in lost_items:
                print("Item:", lost["item"])
                print("Location:", lost["location"])
                print("----------------")

    elif choice == "4":
        print("\n--- FOUND ITEMS ---")

        if len(found_items) == 0:
            print("No found items reported.")
        else:
            for found in found_items:
                print("Item:", found["item"])
                print("Location:", found["location"])
                print("----------------")

    elif choice == "5":
        search = input("Enter item name to search: ").lower()

        print("\n--- SEARCH RESULTS ---")

        found = False

        for item in lost_items:
            if search in item["item"].lower():
                print("Lost:", item["item"], "| Location:", item["location"])
                found = True

        for item in found_items:
            if search in item["item"].lower():
                print("Found:", item["item"], "| Location:", item["location"])
                found = True

        if not found:
            print("No matching items found.")
    elif choice == "6":
        for lost in lost_items:
            for found in found_items:
                if lost["item"].lower() == found["item"].lower():
                    lost["item"]
                    lost["location"]
                    found["location"]
                    print("item:",lost["item"])
                    print("location:",lost["location"])
                    print("found:",found["location"])

    elif choice == "7":
        print("Thank you for using Campus Lost & Found!")
        break

    else:
        print("❌ Invalid choice. Please try again.")