# Homework - Read Contacts from CSV using DictReader

import csv

# Letter to filter contacts by
letter = "A"

print("Contacts starting with", letter + ":")

# Open contacts.csv and read it with DictReader
with open("contacts.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        name = row["Name"]
        phone = row["Phone"]

        # Check if the name starts with the chosen letter
        if name.startswith(letter):
            print(name, "-", phone)
