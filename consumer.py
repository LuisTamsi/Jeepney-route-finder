import requests

BASE_URL = "http://127.0.0.1:5000/reservations"


def show(label, res):
    print(f"\n=== {label} ===")
    print("Status:", res.status_code)
    print("Body:", res.json())


def main():
    data = {
        "lab": "Cisco-Lab",
        "pc_number": 5,
        "student_name": "Adrian Dizon",
        "date": "2026-11-28",
        "time_slot": "10:00-12:00",
    }

    res = requests.post(BASE_URL, json=data)
    show("POST Create (201)", res)
    res_id = res.json().get("reservation", {}).get("reservation_id")

    show("POST Duplicate (409)", requests.post(BASE_URL, json=data))
    show("GET One (200)", requests.get(f"{BASE_URL}/{res_id}"))

    updated = {**data, "pc_number": 6, "time_slot": "13:00-15:00"}
    show("PUT Update (200)", requests.put(f"{BASE_URL}/{res_id}", json=updated))
    show("DELETE One (200)", requests.delete(f"{BASE_URL}/{res_id}"))

    show("GET After Delete (404)", requests.get(f"{BASE_URL}/{res_id}"))
    show("GET Missing ID (404)", requests.get(f"{BASE_URL}/RES-99999"))


if __name__ == "__main__":
    main()