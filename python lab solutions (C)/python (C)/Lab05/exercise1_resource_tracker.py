# Lab 05 - Exercise 1
# Campus Resource Tracker
# each resource = [id, name, category, quantity]

resources = [
    [101, "Laptop", "Electronics", 8],
    [102, "Projector", "Electronics", 0],
    [103, "Whiteboard", "Classroom", 5],
    [104, "Microphone", "Audio", 3],
    [105, "Camera", "Electronics", 2]
]


def display_resources(resources):
    if len(resources) == 0:
        print("No resources to show.")
        return

    print(f"{'ID':<6}{'Name':<14}{'Category':<14}{'Quantity'}")
    print("-" * 42)
    for r in resources:
        print(f"{r[0]:<6}{r[1]:<14}{r[2]:<14}{r[3]}")


def search_by_category(resources, category):
    found = False
    for r in resources:
        # lower() so that "electronics" also matches "Electronics"
        if r[2].lower() == category.lower():
            print(f"{r[0]}  {r[1]}  (Qty: {r[3]})")
            found = True

    if not found:
        print("No resource found in category:", category)


def find_unavailable(resources):
    unavailable = []
    for r in resources:
        if r[3] == 0:
            unavailable.append(r)
    return unavailable




def find_by_id(resources, res_id):
    for r in resources:
        if r[0] == res_id:
            return r
    return None   # not found


def add_resource(resources, res_id, name, category, qty):
    if qty < 0:
        print(f"Error: quantity can't be negative ({name}: {qty}). Not added.")
        return False
    if find_by_id(resources, res_id) is not None:
        print(f"Error: ID {res_id} already exists. Not added.")
        return False
    resources.append([res_id, name, category, qty])
    print(f"{name} added successfully.")
    return True


# ---------------- main ----------------

print("===== All Resources =====")
display_resources(resources)

print("\n===== Electronics =====")
search_by_category(resources, "Electronics")

print("\n===== Unavailable Resources =====")
unavail = find_unavailable(resources)
if len(unavail) == 0:
    print("Everything is available.")
else:
    for r in unavail:
        print(f"{r[0]}  {r[1]} is out of stock")


# ---------------- testing ----------------
print("\n\n========== TESTING ==========")

# 1. unknown resource id
print("\nTest 1: Searching for unknown ID 999")
r = find_by_id(resources, 999)
if r is None:
    print("Resource with ID 999 does not exist.")
else:
    print(r)

# 2. negative quantity
print("\nTest 2: Adding a resource with negative quantity")
add_resource(resources, 106, "Speaker", "Audio", -4)

# 3. resource with zero units
print("\nTest 3: Resource with zero units")
add_resource(resources, 107, "Tripod", "Electronics", 0)
for r in find_unavailable(resources):
    print(f"{r[1]} has 0 units -> shown as unavailable")

# 4. empty resource list
print("\nTest 4: Empty resource list")
empty = []
display_resources(empty)
search_by_category(empty, "Electronics")
print("Unavailable items in empty list:", find_unavailable(empty))

