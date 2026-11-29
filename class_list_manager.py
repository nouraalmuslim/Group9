# MIS 211 Bonus Assignment (GitHub Teamwork)

names = ["Sara", "Noura", "Lama", "Reem", "Amal", "Lama"]

 # =====  Each student adds her function BELOW this line  =====
# Written by:Noura (task 5)
def to_upper(names):
    result = []
    for name in names:
        result.append(name.upper())
    return result
# Written by:Munirah (task 1)
def count_names(names):
    return len(names)

# Written by:Neeam (task 8)
def sort_names(names):
    return sorted(names)

# Written by:Joud (task 3)
def remove_duplicates(names):
    result = []
    for name in names:
        if name not in result:
            result.append(name)
    return result

# =====  Each student adds her function ABOVE this line  =====

def main():
    print("Welcome to the Class List Manager!")
    print("Class list:", names)
    print("Uppercase names:", to_upper(names))
    print("Number of names:", count_names(names))
    print("Sorted names:", sort_names(names))
    print("Names without duplicates:", remove_duplicates(names))
    # Each student calls her function here, for example:
    

main()


