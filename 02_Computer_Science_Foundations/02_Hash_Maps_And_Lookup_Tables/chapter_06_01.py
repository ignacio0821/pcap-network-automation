person = {
    "First_Name": "Agent",
    "Last_Name": "Smith",
    "Age": "100",
    "City": "Mega City",
}
bio_info = person.get("First_Name", "Unknown")
print(bio_info)
bio_info = person.get("Last_Name", "Unknown")
print(bio_info)
bio_info = person.get("Age", "Unknown")
print(bio_info)
bio_info = person.get("City", "Unknown")
print(bio_info)
