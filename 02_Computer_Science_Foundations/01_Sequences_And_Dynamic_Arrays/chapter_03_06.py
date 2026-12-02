# Guest list

people = ["Abe Lincoln", "Geronimo", "Patton", "JFK", "Danny Trejo"]
people_popped = people.pop(3)
people.insert(3, "McArthur")
print(people)
print(f"[!] ATTENTION: JFK can no longer attend the Year end bash")

print(f" Please attend the end of the Year Bash -- {people}\n")
people.insert(0, "Hercules")
people.append("Elvis")
print(
    f"[!] Attention: I am happy to inform all we have found a massive round table for the year end event! {people}"
)
