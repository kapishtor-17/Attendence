def get_input(prompt):
    """Get input safely and prevent empty responses."""
    value = input(prompt).strip()
    while value == "":
        print("⚠️  This field cannot be empty. Please try again.")
        value = input(prompt).strip()
    return value


# --- Collect Input ---
div = get_input("What is your division? ")
session_takenby = get_input("Who is the session taken by? ")
lecture_name = get_input("What is your lecture name? ")
password = get_input("What is your password? ")

# --- Password Logic ---
password_by_sir = "1234"

print("\n--------------------------\n")

if password == password_by_sir:
    print("✔️  Attendance is given")
    print("The lecture was taken:")
    print(f"• Division: {div}")
    print(f"• Session taken by: {session_takenby}")
    print(f"• Lecture Topic: {lecture_name}")
else:
    print("❌ Attendance NOT given — Incorrect password")

print("\n--------------------------")
