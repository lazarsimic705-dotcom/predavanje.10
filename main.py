

import json

# r -> Read (citanje podataka)

with open("data/user.json", "r") as file:
    data = json.load(file)
    data.append({
        "name": "Petar Simic",
        "age": 30,
        "gander": "male"
    })

print(data)

# W -> Write
with open("data/user.json", "w") as file:
    json.dump(data, file, indent=4)

# ident=4 -> Lepse upisivanje u user.json file