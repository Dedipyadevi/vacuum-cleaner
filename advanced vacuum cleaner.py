# Rooms and their parts
rooms = {
    "Bedroom": ["Left", "Center", "Right"],
    "Kitchen": ["Left", "Center", "Right"],
    "Hall": ["Left", "Center", "Right"]
}

# Step 1: Initially all rooms are dirty
print("\nSTEP 1: INITIALLY ALL ROOMS ARE DIRTY\n")
room_status = {}
for room, parts in rooms.items():
    room_status[room] = {part: "dirty" for part in parts}
    print(room, ":", room_status[room])

# Step 2: Before cleaning – dirty locations
print("\nSTEP 2: BEFORE CLEANING (DIRTY LOCATIONS)\n")
for room, parts in room_status.items():
    for part, status in parts.items():
        if status == "dirty":
            print(f"{room} - {part} is DIRTY")

# Step 3: Each room divided into 3 parts
print("\nSTEP 3: EACH ROOM IS DIVIDED INTO 3 PARTS\n")
for room, parts in rooms.items():
    print(room, "->", parts)

# Step 4: Vacuum cleaner cleans all rooms
print("\nSTEP 4: CLEANING PROCESS STARTED\n")
for room in room_status:
    for part in room_status[room]:
        room_status[room][part] = "cleaned"
        print(f"Cleaning {room} - {part}")

# Step 5: All rooms are cleaned
print("\nSTEP 5: ALL ROOMS ARE CLEANED\n")
for room, parts in room_status.items():
    print(room, ":", parts)

# Performance calculation
total_parts = sum(len(parts) for parts in rooms.values())
cleaned_parts = sum(
    1 for room in room_status
    for part in room_status[room]
    if room_status[room][part] == "cleaned"
)

performance = (cleaned_parts / total_parts) * 100

# Step 6: Declare performance and status
print("\nSTEP 6: PERFORMANCE & STATUS\n")
print("{:<15} {:<15} {:<10}".format("Performance", "Percentage", "Status"))
print("-" * 40)
print("{:<15} {:<15} {:<10}".format(
    "Vacuum Cleaner", f"{performance:.0f}%", "SUCCESS"
))

# Final message
print("\nTHANK YOU FOR USING VACUUM CLEANER 😊")
