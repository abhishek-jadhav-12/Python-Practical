age = int(input("Enter your age: "))
is_member = input("Are you a member? (yes/no): ").strip().lower()

if age >= 60:
    if is_member == "yes":
        print("30% senior discount!")
    else:
        print("20% senior discount.")
else:
    print("Not eligible for a senior discount.")
    