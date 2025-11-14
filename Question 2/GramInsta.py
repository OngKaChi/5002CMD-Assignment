from UDGraph import Graph
from Person import Person

# ====== INITIALIZE DATA ======
graph = Graph()

# Create 5 Persons objects
Alice = Person("Alice", "Female", "Loves baby care products.", "public")
Bob = Person("Bob", "Male", "New dad sharing experiences.", "public")
Carol = Person("Carol", "Female", "Sleep consultant for infants.", "private")
David = Person("David", "Male", "Baby nutrition specialist.", "public")
Eve = Person("Eve", "Female", "Toy reviewer.", "public")

people = [Alice, Bob, Carol, David, Eve]

# Add users to graph
for person in people:
    graph.addVertex(person)

# Define follow relationships (directed edges)
graph.addEdge(Alice, Bob)
graph.addEdge(Alice, Eve)

graph.addEdge(Bob, Alice)
graph.addEdge(Bob, Carol)

graph.addEdge(Carol, David)

graph.addEdge(Eve, Bob)

graph.addEdge(David, Eve)

# ====== MENU SYSTEM ======
def find_person_by_name(name):
    for person in people:
        if person.name.lower() == name.lower():
            return person
    return None

def display_menu():
    print("\n-------------------------------")
    print("=== Social Media Graph Menu ===")
    print("-------------------------------")
    print("1. Display all users")
    print("2. View user profile")
    print("3. View followed accounts")
    print("4. View followers")
    print("5. Add new user")
    print("6. Follow/Unfollow a user")
    print("7. Exit")
    print("-------------------------------")

def main():
    choice = ""
    while choice != 7:
        display_menu()
        choiceFor6 = ""
        choice = input("Enter choice: ")

        if choice == "1":
            i=0
            print("\n-------------------")
            print("===    Users    ===")
            print("-------------------")
            for person in people:
                i+=1
                print(i, person.name)
            print("-------------------")
            back = input("Enter to return")

        elif choice == "2":
            name = input("Enter user name: ")
            person = find_person_by_name(name)
            print("-------------------------------")
            if person:
                print("\nProfile Details:")
                print(person)
            else:
                print("User not found.")

        elif choice == "3":
            name = input("Enter user name: ")
            person = find_person_by_name(name)
            print("-------------------------------")
            i=0
            if person:
                following = graph.listOutgoingAdjacentVertex(person)
                if len(following) > 1:
                    print(f"\n{person.name} is following:")
                    print("-------------------------------")
                    for f in following:
                        i+=1
                        print(i, "", f.name)
                    print("-------------------------------")
                else:
                    print(f"{person.name} is not following anyone.")
            else:
                print("User not found.")

        elif choice == "4":
            name = input("Enter user name: ")
            person = find_person_by_name(name)
            print("-------------------------------")
            i=0
            if person:
                followers = graph.listIncomingEdges(person)
                if followers:

                    print(f"\nFollowers of {person.name}:")
                    print("-------------------------------")
                    for f in followers:
                        i+=1
                        print(i,"", f.name)
                    print("-------------------------------")
                else:
                    print(f"{person.name} has no followers.")
            else:
                print("User not found.")

        elif choice == "5":
            print("-------------------------------")
            name = input("Enter name: ")
            gender = input("Enter gender: ")
            bio = input("Enter bio: ")
            privacy = input("Enter privacy (public/private): ").lower()
            print("-------------------------------")
            new_person = Person(name, gender, bio, privacy)
            people.append(new_person)
            graph.addVertex(new_person)
            print("New user added successfully!")
            print("-------------------------------")

        elif choice == "6":
            print("\n-----------------------")
            print("=== Follow/Unfollow ===")
            print("-----------------------")
            print("1. Follow a user")
            print("2. Unfollow a user")
            print("3. Exit")
            print("-----------------------")
            choiceFor6 = input("Enter your choice: ")
            if choiceFor6 == "1":
                from_user = input("Enter follower name: ")
                to_user = input("Enter person to follow: ")
                follower = find_person_by_name(from_user)
                followee = find_person_by_name(to_user)
                if follower and followee:
                    graph.addEdge(follower, followee)
                    print(f"{follower.name} now follows {followee.name}.")
                else:
                    print("Invalid users entered.")

            elif choiceFor6 == "2":
                from_user = input("Enter unfollower name: ")
                to_user = input("Enter person to unfollow: ")
                follower = find_person_by_name(from_user)
                followee = find_person_by_name(to_user)
                if follower and followee:
                    graph.removeEdge(follower, followee)
                    print(f"{follower.name} has unfollowed {followee.name}.")
                else:
                    print("Invalid users entered.")

            elif choiceFor6 == "3":
                break

            else:
                print("Invalid choice. Try again.")

        elif choice == "7":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == '__main__':
    main()