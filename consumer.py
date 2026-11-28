import requests

BASE_URL = "http://127.0.0.1:5000/reservations"
summary = []


def show(method, endpoint, label, res):
    print(f"\n=== {label} ({method} {endpoint}) ===")
    print("Status:", res.status_code)
    print("Body:", res.json())
    summary.append(f"{method} {endpoint} [{label}] -> {res.status_code}")


def main():
    data = {
        "student_name": "Adrian Dizon",
        "lab": "Cisco-Lab",
        "pc_number": 5,
        "date": "2026-11-28",
        "time_slot": "10:00-12:00",
    }

    res = requests.post(BASE_URL, json=data)
    show("POST", "/reservations", "Create", res)
    res_id = res.json()["reservation"]["reservation_id"]

    show("POST", "/reservations", "Duplicate Check", requests.post(BASE_URL, json=data))
    show("GET", f"/reservations/{res_id}", "Read One", requests.get(f"{BASE_URL}/{res_id}"))

    updated = {**data, "pc_number": 6, "time_slot": "13:00-15:00"}
    show("PUT", f"/reservations/{res_id}", "Update", requests.put(f"{BASE_URL}/{res_id}", json=updated))
    show("DELETE", f"/reservations/{res_id}", "Delete", requests.delete(f"{BASE_URL}/{res_id}"))

    show("GET", f"/reservations/{res_id}", "Read After Delete", requests.get(f"{BASE_URL}/{res_id}"))
    show("GET", "/reservations/RES-99999", "Missing ID Error", requests.get(f"{BASE_URL}/RES-99999"))

    print("\n--- Summary Report ---")
    for line in summary:
        print(line)


if __name__ == "__main__":
    main()