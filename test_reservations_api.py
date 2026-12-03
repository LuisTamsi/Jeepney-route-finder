import requests
from datetime import datetime

API_URL = "https://nspw0h7z-5000.asse.devtunnels.ms/reservations"


def display_response(result):
    if "error" in result:
        print("\nError:", result["error"])
        return
    if "message" in result:
        print("\n" + result["message"])

    if "reservations" in result:
        reservations = result["reservations"]
        print(f"\nTotal reservations: {len(reservations)}")
        if not reservations:
            print("No reservations found.")
    elif "reservation" in result:
        reservations = [result["reservation"]]
    elif "reservation_id" in result:
        reservations = [result]
    else:
        return

    for reservation in reservations:
        print("\nReservation ID:", reservation.get("reservation_id", "N/A"))
        print("Student Name:", reservation.get("student_name", "N/A"))
        print("Laboratory:", reservation.get("lab", "N/A"))
        print("PC Number:", reservation.get("pc_number", "N/A"))
        print("Date:", reservation.get("date", "N/A"))
        print("Time Slot:", reservation.get("time_slot", "N/A"))


def send_request(method, data=None, path=""):
    try:
        response = requests.request(
            method,
            API_URL + path,
            json=data,
            timeout=15,
        )

        result = response.json()
        if isinstance(result, dict):
            display_response(result)
        else:
            print("Invalid response from server. Expected reservation details.")

    except requests.RequestException as error:
        print("Connection error:", error)

    except ValueError:
        print("Invalid response from server.")


def required_input(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field is required. Please enter a value.")


def get_reservation_id():
    allowed_characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-"
    while True:
        reservation_id = required_input("Full Reservation ID (example: RES-89421): ")
        valid_characters = all(char in allowed_characters for char in reservation_id)
        if valid_characters and reservation_id.strip("-"):
            return reservation_id
        print("Use only letters, numbers, and hyphens in the reservation ID.")


def get_details():
    while True:
        booking_date = required_input("Date (YYYY-MM-DD): ")
        try:
            datetime.strptime(booking_date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD, for example 2026-12-01.")

    lab = required_input("Laboratory: ")
    while True:
        try:
            pc_number = int(required_input("PC Number: "))
            if pc_number > 0:
                break
        except ValueError:
            pass
        print("PC number must be a positive whole number, for example 5.")

    student_name = required_input("Student Name: ")
    while True:
        time_slot = required_input("Time Slot (HH:MM-HH:MM): ")
        try:
            start, end = time_slot.split("-")
            if datetime.strptime(start, "%H:%M") < datetime.strptime(end, "%H:%M"):
                break
        except ValueError:
            pass
        print("Enter a valid time range with the end after the start, for example 09:00-11:00.")

    return {
        "date": booking_date,
        "lab": lab,
        "pc_number": pc_number,
        "student_name": student_name,
        "time_slot": time_slot
    }


def main():
    while True:
        print("\nCOMPUTER LAB RESERVATION")
        print("1. View Reservations")
        print("2. Find Reservation")
        print("3. Create Reservation")
        print("4. Update Reservation")
        print("5. Delete Reservation")
        print("0. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            send_request("GET")

        elif choice == "2":
            reservation_id = get_reservation_id()

            send_request("GET", path=f"/{reservation_id}")

        elif choice == "3":
            print("\nCREATE RESERVATION")
            details = get_details()

            send_request("POST", details)

        elif choice == "4":
            print("\nUPDATE RESERVATION")

            reservation_id = get_reservation_id()
            details = get_details()

            send_request("PUT", details, path=f"/{reservation_id}")

        elif choice == "5":
            reservation_id = get_reservation_id()
            send_request("DELETE", path=f"/{reservation_id}")

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
